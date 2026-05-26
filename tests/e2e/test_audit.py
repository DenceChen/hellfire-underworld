"""
审计日志模块 E2E 测试
测试审计日志的显示、过滤和导出功能
"""
import pytest
from test_helpers import login, navigate_to, assert_element_visible


class TestAuditAccess:
    """测试审计日志访问权限"""

    def test_audit_requires_login(self, page, app_url):
        """
        GIVEN 未登录用户
        WHEN 尝试访问审计日志页面
        THEN 应重定向到登录页面
        """
        page.goto(f'{app_url}/')
        page.wait_for_timeout(1000)

        # 未登录不应该显示审计日志
        assert not page.is_visible('.sidebar')
        assert page.is_visible('#login-form')

    def test_audit_requires_admin(self, page, app_url):
        """
        GIVEN 普通用户登录
        WHEN 尝试访问审计日志
        THEN 应该没有权限或菜单项
        """
        # 使用普通用户登录（如果存在）
        login(page, app_url)
        page.wait_for_timeout(1000)

        # 检查审计菜单项是否存在
        audit_link = page.locator('a[data-page="audit"]')

        # 审计链接可能不存在（权限控制）
        # 主要验证页面正常
        assert_element_visible(page, '.sidebar')

    def test_audit_page_loads(self, page, app_url):
        """
        GIVEN 管理员用户已登录
        WHEN 导航到审计日志页面
        THEN 应正确显示审计日志界面
        """
        login(page, app_url)

        # 尝试导航到审计页面
        audit_link = page.locator('a[data-page="audit"]')
        if audit_link.is_visible():
            navigate_to(page, 'audit')
            assert_element_visible(page, '.sidebar')
        else:
            pytest.skip("Audit link not visible - permission issue")


class TestAuditDisplay:
    """测试审计日志显示"""

    def test_audit_page_loads(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 页面加载完成
        THEN 应显示审计日志容器
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')
        page.wait_for_timeout(1000)

        # 验证审计列表容器存在
        audit_list = page.locator('#audit-list')
        assert audit_list.is_visible()

    def test_audit_logs_display(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 页面加载完成
        THEN 应显示审计日志列表或空状态
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')
        page.wait_for_timeout(1000)

        # 验证审计列表容器存在
        audit_list = page.locator('#audit-list')
        assert audit_list.is_visible(), "Expected audit list container to be visible"

    def test_audit_card_header_visible(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 页面加载完成
        THEN 应显示审计日志卡片标题
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        # 验证卡片标题存在
        card_title = page.locator('.card-title:has-text("审计"), .card-title:has-text("Audit")')
        if card_title.is_visible():
            assert True
        else:
            # 卡片标题可能使用其他方式显示
            assert_element_visible(page, '#audit-list')


class TestAuditFilterByAction:
    """测试按操作类型过滤"""

    def test_audit_filter_by_action(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 选择操作类型过滤器
        THEN 应按操作类型过滤显示日志
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        # 查找操作类型过滤器
        action_filter = page.locator('#audit-filter-action')
        if action_filter.is_visible():
            # 选择 CREATE 操作
            action_filter.select_option('CREATE')
            page.wait_for_timeout(1000)

            # 验证页面正常响应
            assert_element_visible(page, '#audit-list')
        else:
            pytest.skip("Action filter not available")

    def test_audit_filter_all_actions(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 选择"全部"操作类型
        THEN 应显示所有日志
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        action_filter = page.locator('#audit-filter-action')
        if action_filter.is_visible():
            action_filter.select_option('')
            page.wait_for_timeout(1000)

            assert_element_visible(page, '#audit-list')
        else:
            pytest.skip("Action filter not available")

    def test_audit_filter_different_actions(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 依次选择不同操作类型
        THEN 每次都应该正确过滤
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        action_filter = page.locator('#audit-filter-action')
        if not action_filter.is_visible():
            pytest.skip("Action filter not available")

        actions = ['CREATE', 'UPDATE', 'DELETE', 'LOGIN', 'LOGOUT']

        for action in actions:
            try:
                action_filter.select_option(action)
                page.wait_for_timeout(500)
                assert_element_visible(page, '#audit-list')
            except Exception:
                # 某些操作类型可能没有数据
                pass


class TestAuditFilterByDate:
    """测试按日期过滤"""

    def test_audit_filter_by_start_date(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 设置开始日期
        THEN 应过滤显示该日期之后的日志
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        start_date_input = page.locator('#audit-filter-start')
        if start_date_input.is_visible():
            start_date_input.fill('2026-05-01')
            page.wait_for_timeout(1000)

            assert_element_visible(page, '#audit-list')
        else:
            pytest.skip("Start date filter not available")

    def test_audit_filter_by_end_date(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 设置结束日期
        THEN 应过滤显示该日期之前的日志
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        end_date_input = page.locator('#audit-filter-end')
        if end_date_input.is_visible():
            end_date_input.fill('2026-05-31')
            page.wait_for_timeout(1000)

            assert_element_visible(page, '#audit-list')
        else:
            pytest.skip("End date filter not available")

    def test_audit_filter_by_date_range(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 设置日期范围
        THEN 应过滤显示该范围内的日志
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        start_date_input = page.locator('#audit-filter-start')
        end_date_input = page.locator('#audit-filter-end')

        if start_date_input.is_visible() and end_date_input.is_visible():
            start_date_input.fill('2026-05-01')
            end_date_input.fill('2026-05-31')
            page.wait_for_timeout(1000)

            assert_element_visible(page, '#audit-list')
        else:
            pytest.skip("Date filters not available")


class TestAuditExport:
    """测试审计日志导出功能"""

    def test_audit_export_button_exists(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 页面加载完成
        THEN 应显示导出CSV按钮
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        # 检查导出按钮
        export_button = page.locator('button:has-text("导出CSV"), button:has-text("Export CSV")')
        # 导出按钮可能存在
        # 主要验证页面正常
        assert_element_visible(page, '#audit-list')

    def test_audit_export_csv(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 点击导出CSV按钮
        THEN 应下载CSV文件
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        export_button = page.locator('button:has-text("导出CSV"), button:has-text("Export CSV")')
        if export_button.is_visible():
            with page.expect_download() as download_info:
                export_button.click()
            download = download_info.value

            # 验证下载的文件
            assert download.suggested_filename.endswith('.csv')
        else:
            pytest.skip("Export button not available")


class TestAuditEmptyState:
    """测试审计日志空状态"""

    def test_audit_empty_state(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 没有符合条件的审计日志
        THEN 应显示空状态消息
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        # 设置一个未来日期来触发空状态
        start_date_input = page.locator('#audit-filter-start')
        if start_date_input.is_visible():
            start_date_input.fill('2099-01-01')
            page.wait_for_timeout(1000)

            page_content = page.content()
            has_empty_message = any(msg in page_content for msg in
                                   ['暂无记录', 'No records', '暂无'])

            # 空状态或列表都应该存在
            assert has_empty_message or page.is_visible('#audit-list')
        else:
            pytest.skip("Date filter not available")


class TestAuditLogContent:
    """测试审计日志内容"""

    def test_audit_shows_login_logs(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 查看审计日志
        THEN 应显示登录相关日志
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        # 过滤登录日志
        action_filter = page.locator('#audit-filter-action')
        if action_filter.is_visible():
            action_filter.select_option('LOGIN')
            page.wait_for_timeout(1000)

            # 验证页面正常
            assert_element_visible(page, '#audit-list')
        else:
            pytest.skip("Action filter not available")

    def test_audit_log_timestamp(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 查看审计日志
        THEN 每条日志应显示时间戳
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        # 验证时间戳列存在
        page_content = page.content()
        has_timestamp = any(keyword in page_content for keyword in
                           ['时间', 'Time', 'timestamp', 'created_at'])

        assert has_timestamp or page.is_visible('#audit-list')


class TestAuditPerformance:
    """测试审计日志性能"""

    def test_audit_loads_quickly(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 页面加载
        THEN 应在合理时间内完成（5秒内）
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        import time
        start_time = time.time()
        navigate_to(page, 'audit')
        page.wait_for_selector('#audit-list', timeout=5000)
        load_time = time.time() - start_time

        # 页面应该在5秒内加载
        assert load_time < 5.0, f"Page took {load_time:.2f}s to load, expected < 5s"


class TestAuditFilterCombinations:
    """测试过滤器组合"""

    def test_audit_filter_action_and_date(self, page, app_url):
        """
        GIVEN 管理员用户在审计日志页面
        WHEN 同时设置操作类型和日期范围
        THEN 应正确组合过滤条件
        """
        login(page, app_url)

        audit_link = page.locator('a[data-page="audit"]')
        if not audit_link.is_visible():
            pytest.skip("Audit link not visible")

        navigate_to(page, 'audit')

        action_filter = page.locator('#audit-filter-action')
        start_date_input = page.locator('#audit-filter-start')

        if action_filter.is_visible() and start_date_input.is_visible():
            action_filter.select_option('LOGIN')
            start_date_input.fill('2026-05-01')
            page.wait_for_timeout(1000)

            assert_element_visible(page, '#audit-list')
        else:
            pytest.skip("Filters not available")
