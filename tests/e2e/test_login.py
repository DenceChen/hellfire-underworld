"""
认证模块 E2E 测试
测试登录、登出和边界情况
遵循 TDD 原则：先写测试，验证失败，再实现功能
"""
import pytest
from test_helpers import login, logout, assert_element_visible, assert_element_not_visible


class TestLoginSuccess:
    """测试成功登录场景"""

    def test_login_success(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 输入正确的用户名和密码并提交
        THEN 应显示主应用界面（.sidebar可见）
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form', timeout=5000)

        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')

        page.wait_for_selector('.sidebar', timeout=5000)
        assert_element_visible(page, '.sidebar')
        assert '地府管理' in page.content() or 'UNDERWORLD' in page.content()


class TestLoginFailure:
    """测试登录失败场景"""

    def test_login_wrong_password(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 输入错误的密码
        THEN 应显示错误提示，不跳转到主页面（#login-form仍可见）
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form', timeout=5000)

        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'wrongpassword')
        page.click('button[type="submit"]')

        # 等待响应
        page.wait_for_timeout(1000)
        # 登录表单应该仍然可见
        assert_element_visible(page, '#login-form')
        # 侧边栏不应该出现
        assert_element_not_visible(page, '.sidebar')

    def test_login_wrong_username(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 输入不存在的用户名
        THEN 应显示错误提示
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form', timeout=5000)

        page.fill('input[name="username"]', 'nonexistent_user')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')

        page.wait_for_timeout(1000)
        assert_element_visible(page, '#login-form')


class TestLoginEdgeCases:
    """测试登录边界情况"""

    def test_login_empty_fields(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 提交空的用户名和密码
        THEN 页面应正常处理，不崩溃（HTML5 required 属性应阻止提交）
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form', timeout=5000)

        # 尝试提交空表单
        page.click('button[type="submit"]')

        # 页面应该仍然显示登录表单
        assert_element_visible(page, '#login-form')
        assert_element_not_visible(page, '.sidebar')

    def test_login_empty_username(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 只输入密码，用户名为空
        THEN 应该不提交或显示验证错误
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form', timeout=5000)

        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')

        assert_element_visible(page, '#login-form')

    def test_login_empty_password(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 只输入用户名，密码为空
        THEN 应该不提交或显示验证错误
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form', timeout=5000)

        page.fill('input[name="username"]', 'admin')
        page.click('button[type="submit"]')

        assert_element_visible(page, '#login-form')


class TestLoginSpecialCharacters:
    """测试特殊字符输入"""

    def test_login_special_chars_in_username(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 输入包含特殊字符的用户名
        THEN 页面不应崩溃，应正常处理
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form', timeout=5000)

        special_inputs = [
            "<script>alert('xss')</script>",
            "'; DROP TABLE users; --",
            "../../../etc/passwd",
            "admin@domain.com",
            "用户名中文",
            "user!@#$%^&*()"
        ]

        for special_input in special_inputs:
            page.fill('input[name="username"]', special_input)
            page.fill('input[name="password"]', 'password123')
            page.click('button[type="submit"]')
            page.wait_for_timeout(500)

            # 页面应该仍然响应，不崩溃
            assert_element_visible(page, '#login-form') or page.is_visible('.sidebar')

            # 如果还在登录页，清除输入继续测试下一个
            if page.is_visible('#login-form'):
                page.fill('input[name="username"]', '')
                page.fill('input[name="password"]', '')

    def test_login_special_chars_in_password(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 输入包含特殊字符的密码
        THEN 页面不应崩溃
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form', timeout=5000)

        special_passwords = [
            "p@ssw0rd!",
            "密码中文",
            "<>",
            "'",
            '"',
            " ",
        ]

        for pwd in special_passwords:
            page.fill('input[name="username"]', 'admin')
            page.fill('input[name="password"]', pwd)
            page.click('button[type="submit"]')
            page.wait_for_timeout(500)

            # 页面应该仍然响应
            assert page.is_visible('#login-form') or page.is_visible('.sidebar')

            # 清除继续测试
            page.fill('input[name="password"]', '')


class TestLogout:
    """测试登出功能"""

    def test_logout(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 点击退出按钮
        THEN 应返回登录页面
        """
        # 先登录
        login(page, app_url)
        assert_element_visible(page, '.sidebar')

        # 登出
        logout(page)

        # 验证返回登录页
        assert_element_visible(page, '#login-form')
        assert_element_not_visible(page, '.sidebar')

    def test_logout_and_login_again(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 登出后重新登录
        THEN 应该能成功登录
        """
        # 第一次登录
        login(page, app_url)
        assert_element_visible(page, '.sidebar')

        # 登出
        logout(page)
        assert_element_visible(page, '#login-form')

        # 重新登录
        login(page, app_url)
        assert_element_visible(page, '.sidebar')


class TestLoginSession:
    """测试会话管理"""

    def test_login_persists_on_navigation(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 导航到不同页面
        THEN 登录状态应保持
        """
        login(page, app_url)

        # 导航到不同页面
        pages_to_visit = ['souls', 'users', 'trials']

        for page_name in pages_to_visit:
            link = page.locator(f'a[data-page="{page_name}"]')
            if link.is_visible():
                link.click()
                page.wait_for_timeout(500)
                # 侧边栏应该始终可见
                assert_element_visible(page, '.sidebar')

    def test_login_after_page_reload(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 刷新页面
        THEN 用户应保持登录状态
        """
        login(page, app_url)
        assert_element_visible(page, '.sidebar')

        # 刷新页面
        page.reload()
        page.wait_for_selector('.sidebar', timeout=5000)

        # 应该仍然登录
        assert_element_visible(page, '.sidebar')
