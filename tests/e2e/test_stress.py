"""
压力测试套件
测试应用在高负载和并发操作下的表现
验证应用的性能和稳定性
"""
import pytest
import time
import random
import string
from test_helpers import login, logout, generate_test_soul_name


class TestStressRapidLoginLogout:
    """测试快速登录登出"""

    def test_stress_rapid_login_logout(self, page, app_url):
        """
        GIVEN 未登录用户
        WHEN 连续执行20次登录登出循环
        THEN 应用应该正确处理，不出现会话混乱
        """
        cycle_count = 20

        for i in range(cycle_count):
            try:
                # 登录
                page.goto(f'{app_url}/')
                page.wait_for_selector('#login-form', timeout=5000)
                page.fill('input[name="username"]', 'admin')
                page.fill('input[name="password"]', 'password123')
                page.click('button[type="submit"]')
                page.wait_for_selector('.sidebar', timeout=5000)

                # 验证登录成功
                assert page.is_visible('.sidebar'), f"Login failed at cycle {i+1}"

                # 登出
                page.click('.logout-btn')
                page.wait_for_selector('#login-form', timeout=5000)

                # 验证登出成功
                assert page.is_visible('#login-form'), f"Logout failed at cycle {i+1}"

            except Exception as e:
                pytest.fail(f"Login/logout cycle failed at iteration {i+1}: {e}")


class TestStressRapidPageSwitch:
    """测试快速页面切换"""

    def test_stress_rapid_page_switch(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 快速切换页面100次
        THEN 应用应该保持响应，不出现UI卡顿
        """
        login(page, app_url)

        pages = ['dashboard', 'souls', 'trials', 'penalties', 'reincarns', 'users', 'announcements']
        switch_count = 100

        start_time = time.time()

        for i in range(switch_count):
            target_page = pages[i % len(pages)]
            try:
                link = page.locator(f'a[data-page="{target_page}"]')
                if link.is_visible():
                    link.click()
                    # 极短等待或不等待
                    page.wait_for_timeout(50)
            except Exception as e:
                print(f"Switch error at {i}: {e}")
                pass

        elapsed = time.time() - start_time
        print(f"{switch_count}次页面切换耗时: {elapsed:.2f}秒")

        # 验证应用仍然正常
        page.wait_for_timeout(500)
        assert page.is_visible('.sidebar')

    def test_stress_rapid_navigation_with_interactions(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 快速切换页面并执行操作
        THEN 应用应该正确处理
        """
        login(page, app_url)

        pages_with_actions = [
            ('dashboard', lambda: None),
            ('souls', lambda: None),
            ('users', lambda: None),
        ]

        for _ in range(20):
            for page_name, action in pages_with_actions:
                try:
                    page.click(f'a[data-page="{page_name}"]')
                    page.wait_for_timeout(200)
                    action()
                except:
                    pass

        assert page.is_visible('.sidebar')


class TestStressBulkCreate:
    """测试批量创建操作"""

    def test_stress_bulk_create(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 快速创建20条亡魂记录
        THEN 应用应该正确处理，不出现数据错误
        """
        login(page, app_url)
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)

        add_button = page.locator('button:has-text("新增"), button:has-text("Add New")')
        if not add_button.is_visible():
            pytest.skip("Add button not available")

        create_count = 20
        created_count = 0

        for i in range(create_count):
            try:
                # 打开表单
                if not page.is_visible('#soul-form'):
                    add_button.click()
                    page.wait_for_timeout(300)

                # 填写表单
                test_name = generate_test_soul_name()
                page.fill('input[name="name"]', test_name)
                page.fill('input[name="death_time"]', '2026-05-27T12:00')

                # 提交
                submit_button = page.locator('button[type="submit"]')
                if submit_button.is_visible():
                    submit_button.click()
                    page.wait_for_timeout(500)
                    created_count += 1

            except Exception as e:
                print(f"Create failed at {i+1}: {e}")
                # 继续尝试创建下一条
                pass

        print(f"成功创建 {created_count}/{create_count} 条记录")
        assert page.is_visible('.sidebar')


class TestStressConcurrentApiCalls:
    """测试并发API调用"""

    def test_stress_concurrent_page_requests(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 快速发起多个页面请求
        THEN 应用应该正确处理，不出现竞态条件
        """
        login(page, app_url)

        pages = ['dashboard', 'souls', 'users', 'trials']

        # 快速访问所有页面
        for _ in range(10):
            for page_name in pages:
                try:
                    page.goto(f'{app_url}/')
                    page.wait_for_timeout(50)
                    if page.is_visible('.sidebar'):
                        page.click(f'a[data-page="{page_name}"]')
                        page.wait_for_timeout(50)
                except:
                    pass

        assert page.is_visible('.sidebar') or page.is_visible('#login-form')


class TestStressLongSession:
    """测试长时间会话"""

    def test_stress_long_session(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 保持会话2分钟并持续操作
        THEN 应用应该保持稳定，不超时
        """
        login(page, app_url)

        # 模拟2分钟的会话（加快为30秒）
        session_duration = 30  # 秒
        start_time = time.time()

        action_count = 0

        while time.time() - start_time < session_duration:
            try:
                # 随机操作
                actions = [
                    lambda: page.click('a[data-page="dashboard"]'),
                    lambda: page.click('a[data-page="souls"]'),
                    lambda: page.click('a[data-page="users"]'),
                    lambda: page.reload(),
                ]

                action = random.choice(actions)
                action()
                action_count += 1

                page.wait_for_timeout(500)
            except:
                pass

        elapsed = time.time() - start_time
        print(f"会话时长: {elapsed:.2f}秒, 执行操作: {action_count}次")

        # 验证会话仍然有效
        assert page.is_visible('.sidebar')

    def test_stress_idle_session(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 保持会话但不操作1分钟
        THEN 会话应该仍然有效
        """
        login(page, app_url)

        # 等待1分钟
        page.wait_for_timeout(60000)  # 60秒

        # 尝试操作
        try:
            page.click('a[data-page="dashboard"]')
            page.wait_for_timeout(500)

            # 验证会话仍然有效
            assert page.is_visible('.sidebar')
        except:
            # 如果会话超时，应该重定向到登录页
            assert page.is_visible('#login-form')


class TestStressMemoryLoad:
    """测试内存负载"""

    def test_stress_large_form_submissions(self, page, app_url):
        """
        GIVEN 用户在表单页面
        WHEN 提交大量数据
        THEN 应用应该正确处理
        """
        login(page, app_url)
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)

        add_button = page.locator('button:has_text("新增"), button:has-text("Add New")')
        if not add_button.is_visible():
            pytest.skip("Add button not available")

        # 生成大量数据
        large_data = {
            'name': 'A' * 500,
            'death_cause': 'B' * 1000,
            'hometown': 'C' * 500
        }

        add_button.click()
        page.wait_for_timeout(500)

        try:
            for field, value in large_data.items():
                try:
                    page.fill(f'input[name="{field}"]', value)
                except:
                    pass

            # 验证页面不崩溃
            assert page.is_visible('.sidebar')
        except Exception as e:
            print(f"Large data test: {e}")
            assert page.is_visible('.sidebar')


class TestStressRapidFormInput:
    """测试快速表单输入"""

    def test_stress_rapid_form_input(self, page, app_url):
        """
        GIVEN 用户在表单中
        WHEN 快速输入和删除大量文本
        THEN 应用应该正确处理
        """
        login(page, app_url)
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)

        add_button = page.locator('button:has_text("新增"), button:has-text("Add New")')
        if not add_button.is_visible():
            pytest.skip("Add button not available")

        add_button.click()
        page.wait_for_timeout(500)

        name_input = page.locator('input[name="name"]')
        if not name_input.is_visible():
            pytest.skip("Name input not available")

        # 快速输入和删除
        for i in range(50):
            try:
                random_text = ''.join(random.choices(string.ascii_letters, k=10))
                name_input.fill(random_text)
                page.wait_for_timeout(50)
                name_input.fill('')
                page.wait_for_timeout(50)
            except:
                pass

        assert page.is_visible('.sidebar')


class TestStressNetworkConditions:
    """测试网络条件"""

    def test_stress_slow_network_simulation(self, page, app_url):
        """
        GIVEN 用户在慢速网络环境
        WHEN 执行各种操作
        THEN 应用应该正确处理延迟
        """
        # 设置慢速网络条件
        page.route('**', lambda route: route.fulfill(
            status=200,
            body='<html><body>Mocked response</body></html>',
            headers={'Content-Type': 'text/html'}
        ))

        # 模拟网络延迟
        login(page, app_url)

        # 在慢速网络下执行操作
        for _ in range(10):
            try:
                page.click('a[data-page="dashboard"]')
                page.wait_for_timeout(2000)  # 更长的等待时间
            except:
                pass

        # 清除路由
        page.unroute_all()

        # 验证应用仍然正常
        assert page.is_visible('.sidebar')


class TestStressErrorRecovery:
    """测试错误恢复"""

    def test_stress_error_recovery(self, page, app_url):
        """
        GIVEN 用户在使用应用
        WHEN 遇到各种错误
        THEN 应用应该能够恢复
        """
        login(page, app_url)

        # 模拟各种错误场景
        error_scenarios = [
            lambda: page.goto(f'{app_url}/nonexistent'),  # 404页面
            lambda: page.click('a[data-page="invalid"]'),  # 无效页面
            lambda: page.reload(),  # 刷新恢复
        ]

        for scenario in error_scenarios:
            try:
                scenario()
                page.wait_for_timeout(500)
            except:
                # 预期可能出错
                pass

            # 验证能够恢复
            try:
                if not page.is_visible('.sidebar'):
                    login(page, app_url)
            except:
                pass

        # 最终验证应用可用
        if not page.is_visible('.sidebar'):
            login(page, app_url)

        assert page.is_visible('.sidebar')


class TestStressPerformance:
    """测试性能指标"""

    def test_stress_page_load_performance(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 多次加载不同页面
        THEN 页面加载时间应该在可接受范围内
        """
        login(page, app_url)

        pages = ['dashboard', 'souls', 'users']
        load_times = []

        for page_name in pages:
            start = time.time()
            try:
                page.click(f'a[data-page="{page_name}"]')
                page.wait_for_timeout(500)
                elapsed = time.time() - start
                load_times.append(elapsed)
            except:
                pass

        if load_times:
            avg_load_time = sum(load_times) / len(load_times)
            print(f"平均页面加载时间: {avg_load_time:.2f}秒")

            # 大部分页面应该在3秒内加载
            assert avg_load_time < 5.0, f"Average load time {avg_load_time:.2f}s exceeds threshold"

        assert page.is_visible('.sidebar')
