import pytest

def test_login_success(page, app_url):
    """测试成功登录"""
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form', timeout=5000)

    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')

    page.wait_for_selector('.sidebar', timeout=5000)
    assert '地府管理' in page.content()

def test_login_failure(page, app_url):
    """测试登录失败"""
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form', timeout=5000)

    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'wrong')
    page.click('button[type="submit"]')

    # 前端使用 alert 显示错误信息，验证没有跳转到主页面
    page.wait_for_timeout(1000)
    assert not page.is_visible('.sidebar')