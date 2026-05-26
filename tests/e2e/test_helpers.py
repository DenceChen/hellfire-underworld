"""
E2E 测试辅助函数模块
提供常用的测试操作和断言函数
"""
import time
from datetime import datetime


def login(page, app_url, username='admin', password='password123', timeout=10000):
    """
    执行登录操作

    Args:
        page: Playwright page 对象
        app_url: 应用 URL
        username: 用户名
        password: 密码
        timeout: 等待超时时间(ms)
    """
    page.goto(f'{app_url}/')

    # 等待页面 JavaScript 渲染完成
    page.wait_for_load_state('networkidle', timeout=10000)
    page.wait_for_selector('#login-form', timeout=timeout)

    page.fill('input[name="username"]', username)
    page.fill('input[name="password"]', password)
    page.click('button[type="submit"]')

    # 登录后等待 API 响应和页面渲染
    page.wait_for_load_state('networkidle', timeout=10000)
    page.wait_for_selector('.sidebar', timeout=timeout)


def logout(page):
    """
    执行登出操作
    """
    page.click('.logout-btn')
    page.wait_for_selector('#login-form', timeout=5000)


def navigate_to(page, page_name, timeout=5000):
    """
    导航到指定页面

    Args:
        page: Playwright page 对象
        page_name: 页面名称 (dashboard, souls, users, audit 等)
        timeout: 等待超时时间(ms)
    """
    link = page.locator(f'a[data-page="{page_name}"]')
    link.click()
    page.wait_for_timeout(500)  # 等待页面加载


def wait_for_content_update(page, selector, timeout=5000):
    """
    等待内容更新

    Args:
        page: Playwright page 对象
        selector: CSS 选择器
        timeout: 等待超时时间(ms)
    """
    page.wait_for_selector(selector, timeout=timeout)


def get_current_date_str():
    """获取当前日期字符串 YYYY-MM-DD"""
    return datetime.now().strftime('%Y-%m-%d')


def generate_test_soul_name():
    """生成测试用亡魂名称"""
    timestamp = int(time.time() * 1000)
    return f"TestSoul_{timestamp}"


def generate_test_username():
    """生成测试用用户名"""
    timestamp = int(time.time() * 1000)
    return f"testuser_{timestamp}"


def assert_element_visible(page, selector, timeout=3000):
    """断言元素可见"""
    assert page.wait_for_selector(selector, timeout=timeout) is not None


def assert_element_not_visible(page, selector):
    """断言元素不可见"""
    assert not page.is_visible(selector)


def assert_text_in_page(page, text):
    """断言文本在页面中"""
    assert text in page.content()


def assert_text_not_in_page(page, text):
    """断言文本不在页面中"""
    assert text not in page.content()


def fill_form(page, form_data):
    """
    填写表单

    Args:
        page: Playwright page 对象
        form_data: 表单数据字典 {name: value}
    """
    for field_name, value in form_data.items():
        page.fill(f'input[name="{field_name}"]', value)


def submit_form(page, form_id='form'):
    """提交表单"""
    page.click(f'#{form_id} button[type="submit"]')
    page.wait_for_timeout(1000)
