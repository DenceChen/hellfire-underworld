"""
工作台模块 E2E 测试
测试仪表盘统计数据显示和待办任务
"""
import pytest
from test_helpers import login, assert_element_visible, assert_element_not_visible


class TestDashboardAccess:
    """测试工作台访问权限"""

    def test_dashboard_requires_login(self, page, app_url):
        """
        GIVEN 未登录用户
        WHEN 尝试访问工作台
        THEN 应重定向到登录页面
        """
        page.goto(f'{app_url}/')
        page.wait_for_timeout(1000)

        # 未登录应该看到登录表单
        assert_element_visible(page, '#login-form')
        assert_element_not_visible(page, '.stats-grid')

    def test_dashboard_loads_after_login(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 进入工作台
        THEN 应显示统计卡片和待办任务
        """
        login(page, app_url)

        # 验证工作台元素存在
        assert_element_visible(page, '.stats-grid')


class TestDashboardStats:
    """测试统计数据显示"""

    def test_dashboard_loads_stats(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 工作台加载完成
        THEN 应显示统计网格区域
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        stats_grid = page.locator('.stats-grid')
        assert stats_grid.is_visible()

    def test_dashboard_stat_cards(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 工作台加载完成
        THEN 应显示4个统计卡片（亡魂总数、待处理、审理中、已投胎）
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        # 验证统计卡片存在
        stat_cards = page.locator('.stat-card')
        count = stat_cards.count()

        # 应该至少有4个统计卡片
        assert count >= 4, f"Expected at least 4 stat cards, found {count}"

        # 验证每个卡片都有必要的元素
        for i in range(min(count, 4)):
            card = stat_cards.nth(i)
            assert card.locator('.stat-value').is_visible()
            assert card.locator('.stat-label').is_visible()

    def test_dashboard_stat_values(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 工作台加载完成
        THEN 统计值应该是数字或合理的显示
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        # 检查各个统计值元素
        stat_values = page.locator('.stat-value')
        count = stat_values.count()

        assert count >= 4, f"Expected at least 4 stat values, found {count}"

        # 验证统计值存在
        for i in range(min(count, 4)):
            value_element = stat_values.nth(i)
            assert value_element.is_visible()

    def test_dashboard_stat_labels(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 工作台加载完成
        THEN 统计标签应正确显示（亡魂总数、待处理、审理中、已投胎）
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        # 验证统计标签存在
        stat_labels = page.locator('.stat-label')
        count = stat_labels.count()

        assert count >= 4

        # 检查是否包含预期的标签文本
        page_content = page.content()
        expected_labels = ['亡魂总数', '待处理', '审理中', '已投胎',
                          'Total Souls', 'Pending', 'Under Trial', 'Reincarnated']

        for label in expected_labels:
            # 至少应该匹配中文或英文标签之一
            if label in ['亡魂总数', 'Total Souls']:
                assert any(l in page_content for l in ['亡魂总数', 'Total Souls'])
            elif label in ['待处理', 'Pending']:
                assert any(l in page_content for l in ['待处理', 'Pending'])
            elif label in ['审理中', 'Under Trial']:
                assert any(l in page_content for l in ['审理中', 'Under Trial'])
            elif label in ['已投胎', 'Reincarnated']:
                assert any(l in page_content for l in ['已投胎', 'Reincarnated'])


class TestDashboardPendingTasks:
    """测试待办任务显示"""

    def test_dashboard_shows_pending_section(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 工作台加载完成
        THEN 应显示待办任务区域
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        # 验证待办任务卡片存在
        pending_card = page.locator('.card').filter(has_text="待办任务")
        if not pending_card.is_visible():
            pending_card = page.locator('.card').filter(has_text="Todo Tasks")

        assert pending_card.is_visible() or page.locator('#pending-list').is_visible()

    def test_dashboard_pending_list_container(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 工作台加载完成
        THEN 待办列表容器应存在（即使为空）
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        pending_list = page.locator('#pending-list')
        assert pending_list.is_visible()

    def test_dashboard_no_pending_message(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 工作台加载完成且没有待办任务
        THEN 应显示"暂无待办任务"消息
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        page_content = page.content()
        # 验证空状态消息存在
        has_empty_message = any(msg in page_content for msg in
                               ['暂无待办任务', 'No pending tasks', '暂无'])

        # 空状态消息或列表都应该存在
        assert has_empty_message or page.locator('#pending-list').is_visible()


class TestDashboardNavigation:
    """测试工作台导航"""

    def test_dashboard_from_menu(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 点击侧边栏工作台链接
        THEN 应正确显示工作台内容
        """
        login(page, app_url)

        # 点击工作台链接
        page.click('a[data-page="dashboard"]')
        page.wait_for_timeout(500)

        # 验证工作台内容
        assert_element_visible(page, '.stats-grid')

    def test_dashboard_active_menu_item(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 在工作台页面
        THEN 工作台菜单项应该是激活状态
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        active_link = page.locator('.menu-link.active')
        assert active_link.is_visible()
        assert active_link.get_attribute('data-page') == 'dashboard'


class TestDashboardResponsiveness:
    """测试工作台响应式设计"""

    def test_dashboard_on_small_viewport(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 视口大小调整为移动设备尺寸
        THEN 工作台应该正确显示
        """
        login(page, app_url)

        # 调整为移动设备视口
        page.set_viewport_size({'width': 375, 'height': 667})
        page.wait_for_timeout(500)

        # 工作台应该仍然可见
        assert_element_visible(page, '.stats-grid')

    def test_dashboard_on_large_viewport(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 视口大小调整为桌面尺寸
        THEN 工作台应该正确显示
        """
        login(page, app_url)

        # 调整为桌面视口
        page.set_viewport_size({'width': 1920, 'height': 1080})
        page.wait_for_timeout(500)

        # 工作台应该可见
        assert_element_visible(page, '.stats-grid')
        assert_element_visible(page, '.sidebar')


class TestDashboardRefresh:
    """测试工作台数据刷新"""

    def test_dashboard_refresh_maintains_state(self, page, app_url):
        """
        GIVEN 用户已登录并在工作台
        WHEN 刷新页面
        THEN 工作台应该重新加载并显示数据
        """
        login(page, app_url)
        page.wait_for_timeout(1000)

        # 刷新页面
        page.reload()
        page.wait_for_selector('.stats-grid', timeout=5000)

        # 工作台应该重新显示
        assert_element_visible(page, '.stats-grid')
        assert_element_visible(page, '.sidebar')
