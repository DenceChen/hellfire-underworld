import pytest

def test_dashboard_stats(page, app_url):
    """测试工作台统计数据"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.wait_for_selector('.stats-grid', timeout=5000)
    assert page.is_visible('.stats-grid')

def test_user_list(page, app_url):
    """测试用户列表"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="users"]')
    page.wait_for_selector('#user-list', timeout=5000)
    assert page.is_visible('#user-list')