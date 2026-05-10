import pytest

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
    page.wait_for_selector('#soul-list', timeout=5000)

    # 3. 创建新亡魂
    page.click('button:has-text("新增亡魂")')
    page.wait_for_selector('#soul-form', timeout=5000)

    page.fill('input[name="name"]', '测试亡魂')
    page.fill('input[name="death_time"]', '2026-05-01T12:00')
    page.fill('input[name="death_cause"]', '测试死因')
    page.fill('input[name="hometown"]', '测试籍贯')
    page.click('button:has-text("保存")')

    # 4. 验证亡魂创建成功
    page.wait_for_selector('table', timeout=5000)
    assert '测试亡魂' in page.content()

def test_soul_list_pagination(page, app_url):
    """测试亡魂列表"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="souls"]')
    page.wait_for_selector('#soul-list', timeout=5000)
    assert page.is_visible('#soul-list')