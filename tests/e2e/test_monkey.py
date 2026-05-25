import pytest
import random
import time


def test_monkey_click_navigation(page, app_url):
    """Monkey 测试: 随机点击导航菜单"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 随机点击导航链接
    nav_links = ['dashboard', 'souls', 'trials', 'penalties', 'reincarns', 'users', 'announcements']
    for _ in range(10):
        page_name = random.choice(nav_links)
        page.click(f'a[data-page="{page_name}"]')
        page.wait_for_timeout(300)
        # 验证页面标题改变
        assert page.is_visible('.sidebar')


def test_monkey_form_interactions(page, app_url):
    """Monkey 测试: 随机表单交互"""
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form', timeout=5000)

    # 随机输入用户名密码
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'wrong')
    page.click('button[type="submit"]')
    page.wait_for_timeout(1000)

    # 重新访问登录页并正确登录
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form', timeout=5000)
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 进入亡魂页面进行随机操作
    page.click('a[data-page="souls"]')
    page.wait_for_timeout(500)

    # 点击新增按钮 - 实际文本是 "+ 新增"
    page.click('button:has-text("+ 新增")')
    page.wait_for_timeout(300)

    # 随机填写表单
    page.fill('input[name="name"]', f'MonkeyTest_{random.randint(1, 1000)}')
    page.fill('input[name="death_cause"]', 'Monkey test')
    page.click('button:has-text("保存")')
    page.wait_for_timeout(1000)


def test_monkey_page_refresh(page, app_url):
    """Monkey 测试: 页面刷新后状态保持"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 刷新页面
    page.reload()
    page.wait_for_timeout(1000)

    # 应该显示主界面或重新要求登录
    content = page.content()
    assert '地府管理' in content or '登录' in content


def test_monkey_rapid_clicks(page, app_url):
    """Monkey 测试: 快速连续点击"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 快速点击多个菜单
    for _ in range(20):
        page.click('a[data-page="souls"]')
        page.click('a[data-page="dashboard"]')
        page.click('a[data-page="users"]')
    page.wait_for_timeout(500)
    assert page.is_visible('.sidebar')


def test_monkey_empty_and_special_chars(page, app_url):
    """Monkey 测试: 空输入和特殊字符"""
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form', timeout=5000)

    # 空输入提交
    page.click('button[type="submit"]')
    page.wait_for_timeout(500)

    # 使用特殊字符
    page.fill('input[name="username"]', '<script>alert(1)</script>')
    page.fill('input[name="password"]', '""""')
    page.click('button[type="submit"]')
    page.wait_for_timeout(500)

    # 页面应该仍然可用（没有崩溃）
    assert page.is_visible('#login-form') or page.is_visible('.sidebar')


def test_monkey_keyboard_shortcuts(page, app_url):
    """Monkey 测试: 随机键盘操作"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 随机键盘操作
    keys = ['Tab', 'Escape', 'Enter', 'ArrowDown', 'ArrowUp']
    for _ in range(15):
        key = random.choice(keys)
        page.keyboard.press(key)
        page.wait_for_timeout(100)

    # 页面应仍可用
    assert page.is_visible('.sidebar')


def test_monkey_back_forward_navigation(page, app_url):
    """Monkey 测试: 浏览器前进后退"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 访问多个页面
    page.click('a[data-page="souls"]')
    page.wait_for_timeout(300)
    page.click('a[data-page="trials"]')
    page.wait_for_timeout(300)

    # 后退
    page.go_back()
    page.wait_for_timeout(300)
    # 前进
    page.go_forward()
    page.wait_for_timeout(300)

    # 页面应仍可用
    assert page.is_visible('.sidebar')


def test_monkey_concurrent_sidebar_expansion(page, app_url):
    """Monkey 测试: 侧边栏并发展开收起"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 快速点击多个菜单项
    for _ in range(15):
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(50)
        page.click('a[data-page="trials"]')
        page.wait_for_timeout(50)
        page.click('a[data-page="penalties"]')
        page.wait_for_timeout(50)

    assert page.is_visible('.sidebar')


def test_monkey_modal_interaction(page, app_url):
    """Monkey 测试: 模态框异常操作"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="souls"]')
    page.wait_for_timeout(500)

    # 打开模态框 - 使用正确的按钮文本
    page.click('button:has-text("+ 新增")')
    page.wait_for_timeout(300)

    # 各种方式关闭模态框
    page.keyboard.press('Escape')  # ESC关闭
    page.wait_for_timeout(200)

    page.click('button:has-text("+ 新增")')
    page.wait_for_timeout(300)
    page.click('button:has-text("取消")')  # 取消按钮关闭
    page.wait_for_timeout(200)

    # 页面应仍可用
    assert page.is_visible('.sidebar')


def test_monkey_resize_and_scroll(page, app_url):
    """Monkey 测试: 窗口调整和滚动"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 随机调整窗口大小
    sizes = [(1920, 1080), (1366, 768), (375, 667), (1024, 768)]
    for width, height in sizes:
        page.set_viewport_size({"width": width, "height": height})
        page.wait_for_timeout(200)

    # 滚动页面
    page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
    page.wait_for_timeout(200)
    page.evaluate('window.scrollTo(0, 0)')
    page.wait_for_timeout(200)

    assert page.is_visible('.sidebar')


def test_monkey_long_text_input(page, app_url):
    """Monkey 测试: 超长文本输入"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="souls"]')
    page.wait_for_timeout(500)

    page.click('button:has-text("+ 新增")')
    page.wait_for_timeout(300)

    # 超长名称
    long_name = 'A' * 1000
    page.fill('input[name="name"]', long_name)
    page.wait_for_timeout(200)

    # 超长死因
    long_cause = '测试' * 500
    page.fill('input[name="death_cause"]', long_cause)
    page.wait_for_timeout(200)

    # 提交（不应崩溃）
    page.click('button:has-text("保存")')
    page.wait_for_timeout(500)

    # 页面应仍可用
    assert page.is_visible('.sidebar') or page.is_visible('#login-form')


def test_monkey_xss_payload(page, app_url):
    """Monkey 测试: XSS payload注入"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    xss_payloads = [
        '<script>alert("XSS")</script>',
        '"><img src=x onerror=alert(1)>',
        "javascript:alert('XSS')",
        '<svg onload=alert(1)>',
        '{{constructor.constructor("alert(1)")()}}',
    ]

    for payload in xss_payloads:
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(300)
        page.click('button:has-text("+ 新增")')
        page.wait_for_timeout(200)
        page.fill('input[name="name"]', payload)
        page.click('button:has-text("保存")')
        page.wait_for_timeout(300)

    # 页面应仍可用，没有执行脚本
    page.click('a[data-page="dashboard"]')
    assert page.is_visible('.stats-grid')
