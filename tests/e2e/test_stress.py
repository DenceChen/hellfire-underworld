import pytest
import time
import concurrent.futures
from playwright.sync_api import sync_playwright


def test_stress_rapid_page_navigation(page, app_url):
    """压力测试: 快速连续页面导航"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    start_time = time.time()
    nav_pages = ['dashboard', 'souls', 'trials', 'penalties', 'reincarns', 'users']

    # 50次快速导航
    for i in range(50):
        target = nav_pages[i % len(nav_pages)]
        page.click(f'a[data-page="{target}"]')
        page.wait_for_timeout(100)  # 100ms间隔

    elapsed = time.time() - start_time
    print(f"50次导航耗时: {elapsed:.2f}秒")

    # 验证页面仍可用
    assert page.is_visible('.sidebar')


def test_stress_concurrent_login():
    """压力测试: 10个用户同时登录"""
    def login_task(i):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()

            page.goto(f'http://localhost:5000/')
            page.fill('input[name="username"]', 'admin')
            page.fill('input[name="password"]', 'password123')
            page.click('button[type="submit"]')

            try:
                page.wait_for_selector('.sidebar', timeout=5000)
                result = 'success'
            except Exception:
                result = 'failed'

            context.close()
            browser.close()
            return f"User {i}: {result}"

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(login_task, i) for i in range(10)]
        results = [f.result() for f in concurrent.futures.as_completed(futures)]

    success_count = sum(1 for r in results if 'success' in r)
    print(f"并发登录结果: {success_count}/10 成功")
    assert success_count >= 8  # 至少80%成功


def test_stress_api_burst(page, app_url):
    """压力测试: API突发请求"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 快速连续API调用
    api_calls = [
        '/api/dashboard/stats',
        '/api/souls',
        '/api/trials',
        '/api/users',
        '/api/audit/logs',
    ]

    start_time = time.time()
    for _ in range(20):
        for api in api_calls:
            page.evaluate(f'fetch("{api}").then(r=>r.json())')
    elapsed = time.time() - start_time

    print(f"100次API调用耗时: {elapsed:.2f}秒")
    assert elapsed < 30  # 应该在30秒内完成


def test_stress_form_submission_flood(page, app_url):
    """压力测试: 表单提交洪水"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 进入亡魂页面
    page.click('a[data-page="souls"]')
    page.wait_for_timeout(500)

    success_count = 0
    for i in range(10):
        try:
            page.click('button:has-text("新增亡魂")')
            page.wait_for_timeout(200)
            page.fill('input[name="name"]', f'StressTest_{int(time.time())}_{i}')
            page.fill('input[name="death_cause"]', '压力测试')
            page.click('button:has-text("保存")')
            page.wait_for_timeout(500)
            success_count += 1
        except Exception as e:
            print(f"第{i+1}次提交失败: {e}")

    print(f"表单提交成功率: {success_count}/10")
    assert success_count >= 8


def test_stress_memory_stability(page, app_url):
    """压力测试: 长时间运行内存稳定性"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 模拟用户会话: 导航->操作->返回
    for cycle in range(20):
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(200)
        page.click('a[data-page="dashboard"]')
        page.wait_for_timeout(200)
        page.click('a[data-page="trials"]')
        page.wait_for_timeout(200)

    # 页面应该仍然可用
    page.click('a[data-page="dashboard"]')
    page.wait_for_selector('.stats-grid', timeout=5000)
    assert page.is_visible('.stats-grid')


def test_stress_table_scrolling(page, app_url):
    """压力测试: 大量数据的表格滚动"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 进入亡魂页面
    page.click('a[data-page="souls"]')
    page.wait_for_timeout(1000)

    # 快速滚动
    for _ in range(30):
        page.evaluate('document.querySelector(".table-container").scrollTop += 500')
        page.wait_for_timeout(50)

    # 验证表格仍正常显示
    assert page.is_visible('table')


def test_stress_modal_rapid_open_close(page, app_url):
    """压力测试: 模态框快速开关"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="souls"]')
    page.wait_for_timeout(500)

    # 快速打开关闭模态框
    for i in range(15):
        try:
            page.click('button:has-text("新增亡魂")')
            page.wait_for_timeout(100)
            # 按ESC关闭
            page.keyboard.press('Escape')
            page.wait_for_timeout(100)
        except Exception as e:
            print(f"第{i+1}次操作异常: {e}")

    # 验证主界面可用
    page.click('a[data-page="dashboard"]')
    assert page.is_visible('.sidebar')
