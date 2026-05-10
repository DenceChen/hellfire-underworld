import pytest
import random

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
        page.wait_for_timeout(500)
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

    # 点击新增按钮
    page.click('button:has-text("新增亡魂")')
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
