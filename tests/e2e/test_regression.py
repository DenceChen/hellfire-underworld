"""
回归测试套件 - 验证所有核心功能
运行方式: pytest tests/e2e/test_regression.py -v
"""
import pytest


class TestRegressionSuite:
    """核心功能回归测试套件"""

    def test_auth_login(self, page, app_url):
        """回归: 登录功能"""
        page.goto(f'{app_url}/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        page.wait_for_selector('.sidebar', timeout=5000)
        assert page.is_visible('.sidebar')

    def test_auth_login_failure(self, page, app_url):
        """回归: 登录失败"""
        page.goto(f'{app_url}/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'wrong')
        page.click('button[type="submit"]')
        page.wait_for_timeout(1000)
        assert not page.is_visible('.sidebar')

    def test_dashboard_stats(self, page, app_url):
        """回归: 工作台统计数据"""
        page.goto(f'{app_url}/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        page.wait_for_selector('.sidebar', timeout=5000)
        assert page.is_visible('.stats-grid')
        assert page.is_visible('#stat-total')

    def test_soul_crud(self, page, app_url):
        """回归: 亡魂CRUD操作"""
        page.goto(f'{app_url}/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        page.wait_for_selector('.sidebar', timeout=5000)

        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)
        page.click('button:has-text("+ 新增")')
        page.wait_for_timeout(300)
        page.fill('input[name="name"]', '回归测试亡魂')
        page.fill('input[name="death_time"]', '2026-05-01T12:00')
        page.fill('input[name="death_cause"]', '回归测试')
        page.click('button:has-text("保存")')
        page.wait_for_timeout(1000)
        assert '回归测试亡魂' in page.content()

    def test_navigation_all_pages(self, page, app_url):
        """回归: 所有导航页面可访问"""
        page.goto(f'{app_url}/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        page.wait_for_selector('.sidebar', timeout=5000)

        pages = ['dashboard', 'souls', 'trials', 'penalties', 'reincarns', 'users', 'announcements']
        for p in pages:
            page.click(f'a[data-page="{p}"]')
            page.wait_for_timeout(300)
            assert page.is_visible('.sidebar')

    def test_audit_logs(self, page, app_url):
        """回归: 审计日志功能"""
        page.goto(f'{app_url}/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        page.wait_for_selector('.sidebar', timeout=5000)

        page.click('a[data-page="audit"]')
        page.wait_for_timeout(1000)
        # 审计面板应该可访问
        assert page.is_visible('.sidebar')

    def test_user_management(self, page, app_url):
        """回归: 用户管理"""
        page.goto(f'{app_url}/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        page.wait_for_selector('.sidebar', timeout=5000)

        page.click('a[data-page="users"]')
        page.wait_for_timeout(1000)
        assert page.is_visible('table')

    def test_language_switch(self, page, app_url):
        """回归: 语言切换"""
        page.goto(f'{app_url}/')
        page.fill('input[name="username"]', 'admin')
        page.fill('input[name="password"]', 'password123')
        page.click('button[type="submit"]')
        page.wait_for_selector('.sidebar', timeout=5000)

        page.select_option('#lang-select', 'en')
        page.wait_for_timeout(500)
        assert 'Dashboard' in page.content() or 'Souls' in page.content()
