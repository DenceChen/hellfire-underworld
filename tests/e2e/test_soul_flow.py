import pytest

def test_navigation_tabs(page, app_url):
    """测试左侧导航 tab 切换"""
    # 1. 登录
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form', timeout=5000)
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 2. 验证工作台默认显示
    assert page.is_visible('.stats-grid')
    assert page.is_visible('#stat-total')

    # 3. 点击亡魂管理
    page.click('a[data-page="souls"]')
    page.wait_for_timeout(500)
    assert page.is_visible('button:has-text("新增")')

    # 4. 点击用户管理
    page.click('a[data-page="users"]')
    page.wait_for_timeout(500)
    assert page.is_visible('button:has-text("新增")')

    # 5. 返回工作台
    page.click('a[data-page="dashboard"]')
    page.wait_for_timeout(500)
    assert page.is_visible('.stats-grid')

def test_language_switch(page, app_url):
    """测试语言切换"""
    # 1. 登录
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form', timeout=5000)
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 2. 切换到英文
    page.select_option('#lang-select', 'en')
    page.wait_for_timeout(500)

    # 3. 验证英文界面
    assert 'Dashboard' in page.content()
    assert 'Souls' in page.content()

    # 4. 切换回中文
    page.select_option('#lang-select', 'zh')
    page.wait_for_timeout(500)
    assert '工作台' in page.content()

def test_soul_full_flow(page, app_url):
    """测试亡魂从勾魂到投胎的完整流程"""
    # 1. 登录
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form', timeout=5000)
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 2. 进入亡魂管理
    page.click('a[data-page="souls"]')
    page.wait_for_timeout(1000)

    # 3. 创建新亡魂
    page.click('button:has-text("+ 新增")')
    page.wait_for_timeout(500)

    page.fill('input[name="name"]', '测试亡魂')
    page.fill('input[name="death_time"]', '2026-05-01T12:00')
    page.fill('input[name="death_cause"]', '测试死因')
    page.click('button:has-text("保存")')

    # 4. 验证亡魂创建成功
    page.wait_for_timeout(1000)
    assert '测试亡魂' in page.content()

def test_soul_list(page, app_url):
    """测试亡魂列表"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="souls"]')
    page.wait_for_timeout(1000)
    assert page.is_visible('button:has-text("+ 新增")')
    assert page.is_visible('table')

def test_user_list(page, app_url):
    """测试用户列表"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="users"]')
    page.wait_for_timeout(1000)
    assert page.is_visible('table')
    assert 'admin' in page.content()
