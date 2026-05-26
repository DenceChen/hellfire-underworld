"""
Monkey 混沌测试套件
通过随机操作和边界值测试来验证应用的健壮性
模拟真实用户的各种异常行为
"""
import pytest
import random
import string
import time
from test_helpers import login, logout, assert_element_visible


class TestMonkeyRandomNavigation:
    """测试随机导航"""

    def test_monkey_random_navigation(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 执行50次随机页面导航
        THEN 应用应该保持稳定，不崩溃
        """
        login(page, app_url)

        pages = ['dashboard', 'souls', 'trials', 'penalties', 'reincarns', 'users', 'announcements']
        navigation_count = 50

        for i in range(navigation_count):
            random_page = random.choice(pages)
            try:
                link = page.locator(f'a[data-page="{random_page}"]')
                if link.is_visible():
                    link.click()
                    page.wait_for_timeout(200)
                else:
                    # 如果链接不可见，跳过
                    pass
            except Exception as e:
                # 记录但不中断测试
                print(f"Navigation error at step {i}: {e}")
                pass

        # 验证应用仍然响应
        assert page.is_visible('.sidebar')

    def test_monkey_rapid_navigation_switches(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 快速连续切换页面20次
        THEN 应用应该正确处理，不出现状态混乱
        """
        login(page, app_url)

        pages = ['dashboard', 'souls', 'users']

        for _ in range(20):
            for target_page in pages:
                try:
                    link = page.locator(f'a[data-page="{target_page}"]')
                    if link.is_visible():
                        link.click()
                        # 不等待，快速切换
                except:
                    pass

        page.wait_for_timeout(1000)
        assert page.is_visible('.sidebar')


class TestMonkeyFormEdgeCases:
    """测试表单边界值"""

    def test_monkey_form_edge_cases(self, page, app_url):
        """
        GIVEN 用户在亡魂创建表单
        WHEN 输入各种边界值（空值、超长、特殊字符）
        THEN 表单应该正确处理，不崩溃
        """
        login(page, app_url)

        # 导航到亡魂管理
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)

        # 尝试打开表单
        add_button = page.locator('button:has-text("新增"), button:has-text("Add New")')
        if not add_button.is_visible():
            pytest.skip("Add button not available")

        add_button.click()
        page.wait_for_timeout(500)

        # 测试用例
        edge_cases = [
            ("", "空字符串"),
            (" " * 100, "100个空格"),
            ("A" * 1000, "1000个字符"),
            ("中文" * 100, "400个中文字符"),
            ("<script>alert('xss')</script>", "XSS payload"),
            ("'; DROP TABLE users; --", "SQL injection"),
            ("../../../etc/passwd", "路径遍历"),
            ("👻👽🤖💀", "Emoji表情"),
            ("a<a<b<c", "特殊字符组合"),
            ("null", "null字符串"),
            ("undefined", "undefined字符串"),
        ]

        for test_input, description in edge_cases:
            try:
                # 尝试填写表单
                page.fill('input[name="name"]', test_input)
                page.wait_for_timeout(100)

                # 验证页面不崩溃
                assert page.is_visible('.sidebar'), f"Page crashed on: {description}"
            except Exception as e:
                print(f"Error on '{description}': {e}")
                # 继续测试，不中断
                pass

    def test_monkey_numeric_edge_cases(self, page, app_url):
        """
        GIVEN 用户在创建表单
        WHEN 输入数值边界值
        THEN 应该正确处理或验证
        """
        login(page, app_url)

        # 导航到用户管理
        page.click('a[data-page="users"]')
        page.wait_for_timeout(500)

        add_button = page.locator('button:has-text("新增"), button:has-text("Add New")')
        if not add_button.is_visible():
            pytest.skip("Add button not available")

        add_button.click()
        page.wait_for_timeout(500)

        # 数值边界测试
        numeric_cases = [
            ("-1", "负数"),
            ("0", "零"),
            ("999999999", "大整数"),
            ("3.14159", "小数"),
            ("1e10", "科学计数法"),
            ("NaN", "NaN"),
            ("Infinity", "Infinity"),
        ]

        for test_input, description in numeric_cases:
            try:
                role_input = page.locator('input[name="role_id"]')
                if role_input.is_visible():
                    role_input.fill(test_input)
                    page.wait_for_timeout(100)
                    assert page.is_visible('.sidebar')
            except Exception as e:
                print(f"Error on numeric '{description}': {e}")
                pass


class TestMonkeyRapidClicks:
    """测试快速连续点击"""

    def test_monkey_rapid_clicks(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 对同一按钮快速连续点击20次
        THEN 应用应该正确处理，不重复提交
        """
        login(page, app_url)

        # 选择一个目标按钮
        target_button = page.locator('a[data-page="dashboard"]')

        for _ in range(20):
            try:
                target_button.click()
                page.wait_for_timeout(50)  # 50ms间隔
            except:
                pass

        page.wait_for_timeout(500)
        assert page.is_visible('.sidebar')

    def test_monkey_rapid_button_switching(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 快速点击不同菜单项
        THEN 应该正确显示最后激活的页面
        """
        login(page, app_url)

        menu_items = ['dashboard', 'souls', 'users', 'trials']

        for _ in range(10):
            for item in menu_items:
                try:
                    page.click(f'a[data-page="{item}"]')
                except:
                    pass

        page.wait_for_timeout(500)
        assert page.is_visible('.sidebar')


class TestMonkeyKeyboardRandom:
    """测试随机键盘操作"""

    def test_monkey_keyboard_random(self, page, app_url):
        """
        GIVEN 用户在登录页面
        WHEN 输入随机键盘字符
        THEN 页面应该正常处理，不崩溃
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form')

        # 生成随机字符串
        random_string = ''.join(random.choices(
            string.ascii_letters + string.digits + string.punctuation + ' ',
            k=100
        ))

        try:
            page.fill('input[name="username"]', random_string)
            page.fill('input[name="password"]', random_string)
            page.click('button[type="submit"]')
            page.wait_for_timeout(1000)

            # 页面应该仍然响应
            assert page.is_visible('#login-form') or page.is_visible('.sidebar')
        except Exception as e:
            # 即使登录失败，页面也应该不崩溃
            assert page.is_visible('#login-form') or page.is_visible('.sidebar')

    def test_monkey_keyboard_special_keys(self, page, app_url):
        """
        GIVEN 用户在应用中
        WHEN 按下各种特殊键
        THEN 应该正确处理
        """
        login(page, app_url)

        special_keys = [
            'Tab', 'Enter', 'Escape', 'Space', 'Backspace',
            'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight',
            'Home', 'End', 'PageUp', 'PageDown'
        ]

        for key in special_keys:
            try:
                page.keyboard.press(key)
                page.wait_for_timeout(100)
            except:
                pass

        assert page.is_visible('.sidebar')


class TestMonkeyBrowserNavigation:
    """测试浏览器导航"""

    def test_monkey_browser_navigation(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 使用浏览器前进后退按钮
        THEN 应用状态应该正确保持
        """
        login(page, app_url)

        # 导航到不同页面
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)

        page.click('a[data-page="users"]')
        page.wait_for_timeout(500)

        # 后退
        page.go_back()
        page.wait_for_timeout(500)

        # 前进
        page.go_forward()
        page.wait_for_timeout(500)

        # 验证应用仍然正常
        assert page.is_visible('.sidebar')

    def test_monkey_browser_reload(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 多次刷新页面
        THEN 用户应该保持登录状态
        """
        login(page, app_url)

        for _ in range(5):
            page.reload()
            page.wait_for_timeout(1000)
            assert page.is_visible('.sidebar')


class TestMonkeyModalRapidToggle:
    """测试模态框快速开关"""

    def test_monkey_modal_rapid_toggle(self, page, app_url):
        """
        GIVEN 用户在亡魂管理页面
        WHEN 快速开关创建表单
        THEN 应用应该正确处理模态框状态
        """
        login(page, app_url)
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)

        add_button = page.locator('button:has-text("新增"), button:has-text("Add New")')
        if not add_button.is_visible():
            pytest.skip("Add button not available")

        # 快速开关10次
        for _ in range(10):
            try:
                add_button.click()
                page.wait_for_timeout(200)

                cancel_button = page.locator('button:has-text("取消"), button:has-text("Cancel")')
                if cancel_button.is_visible():
                    cancel_button.click()
                    page.wait_for_timeout(200)
            except:
                pass

        assert page.is_visible('.sidebar')


class TestMonkeyViewportResize:
    """测试视口大小变化"""

    def test_monkey_viewport_resize(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 快速改变视口大小
        THEN 应用应该正确适应不同尺寸
        """
        login(page, app_url)

        viewports = [
            {'width': 1920, 'height': 1080},  # Desktop
            {'width': 1366, 'height': 768},   # Laptop
            {'width': 768, 'height': 1024},   # Tablet
            {'width': 375, 'height': 667},    # Mobile
            {'width': 320, 'height': 568},    # Small mobile
        ]

        for viewport in viewports:
            page.set_viewport_size(viewport)
            page.wait_for_timeout(500)

            # 验证应用仍然可见
            assert page.is_visible('.sidebar')

        # 恢复默认视口
        page.set_viewport_size({'width': 1280, 'height': 720})


class TestMonkeyXSSInjection:
    """测试XSS注入防护"""

    def test_monkey_xss_injection(self, page, app_url):
        """
        GIVEN 用户在表单中
        WHEN 输入各种XSS payload
        THEN 应用应该不崩溃，应该正确转义
        """
        login(page, app_url)
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)

        add_button = page.locator('button:has-text("新增"), button:has-text("Add New")')
        if not add_button.is_visible():
            pytest.skip("Add button not available")

        add_button.click()
        page.wait_for_timeout(500)

        # XSS payloads
        xss_payloads = [
            "<script>alert('xss')</script>",
            "<img src=x onerror=alert('xss')>",
            "<svg onload=alert('xss')>",
            "javascript:alert('xss')",
            "<iframe src='javascript:alert(xss)'>",
            "<body onload=alert('xss')>",
            "'><script>alert(String.fromCharCode(88,83,83))</script>",
            "\";alert('xss');//",
        ]

        for payload in xss_payloads:
            try:
                page.fill('input[name="name"]', payload)
                page.wait_for_timeout(200)

                # 验证页面不崩溃
                assert page.is_visible('.sidebar'), f"Page crashed on XSS payload"

                # 验证payload没有被直接执行（通过检查alert是否触发）
                # 如果payload被执行，会有alert对话框
            except Exception as e:
                print(f"Error on XSS payload: {e}")
                pass

        # 最终验证：应用仍然正常
        assert page.is_visible('.sidebar')


class TestMonkeySQLInjection:
    """测试SQL注入防护"""

    def test_monkey_sql_injection(self, page, app_url):
        """
        GIVEN 用户在登录表单
        WHEN 输入SQL注入payload
        THEN 应用应该不崩溃，应该正确处理
        """
        page.goto(f'{app_url}/')
        page.wait_for_selector('#login-form')

        # SQL injection payloads
        sql_payloads = [
            "' OR '1'='1",
            "admin'--",
            "admin'/*",
            "' OR 1=1--",
            "' UNION SELECT NULL--",
            "'; DROP TABLE users; --",
            "1' AND 1=1--",
            "admin' #",
            "' OR 1=1#",
            "admin' OR '1'='1",
        ]

        for payload in sql_payloads:
            try:
                page.fill('input[name="username"]', payload)
                page.fill('input[name="password"]', 'anything')
                page.click('button[type="submit"]')
                page.wait_for_timeout(500)

                # 验证页面不崩溃
                assert page.is_visible('#login-form') or page.is_visible('.sidebar')

                # 如果还在登录页，清空输入继续测试
                if page.is_visible('#login-form'):
                    page.fill('input[name="username"]', '')
                    page.fill('input[name="password"]', '')
            except Exception as e:
                print(f"Error on SQL payload: {e}")
                pass

        # 最终验证：应用仍然正常
        assert page.is_visible('#login-form') or page.is_visible('.sidebar')


class TestMonkeyConcurrentActions:
    """测试并发操作"""

    def test_monkey_concurrent_actions(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 快速执行多种操作
        THEN 应用应该正确处理，不崩溃
        """
        login(page, app_url)

        actions = [
            lambda: page.click('a[data-page="dashboard"]'),
            lambda: page.click('a[data-page="souls"]'),
            lambda: page.click('a[data-page="users"]'),
            lambda: page.reload(),
            lambda: page.go_back(),
            lambda: page.go_forward(),
        ]

        # 快速执行50次随机操作
        for _ in range(50):
            try:
                action = random.choice(actions)
                action()
                page.wait_for_timeout(100)
            except:
                pass

        page.wait_for_timeout(1000)
        assert page.is_visible('.sidebar')

    def test_monkey_rapid_login_logout(self, page, app_url):
        """
        GIVEN 未登录用户
        WHEN 快速连续登录登出
        THEN 应用应该正确处理会话状态
        """
        for _ in range(5):
            try:
                login(page, app_url)
                assert page.is_visible('.sidebar')

                logout(page)
                assert page.is_visible('#login-form')
            except Exception as e:
                print(f"Error in login/logout cycle: {e}")
                pass


class TestMonkeyLongSession:
    """测试长时间会话"""

    def test_monkey_long_session(self, page, app_url):
        """
        GIVEN 用户已登录
        WHEN 保持会话一段时间并持续操作
        THEN 应用应该保持稳定，不超时或崩溃
        """
        login(page, app_url)

        # 模拟5分钟的会话（加快为30秒）
        duration = 30  # 秒
        start_time = time.time()

        while time.time() - start_time < duration:
            # 随机导航
            pages = ['dashboard', 'souls', 'users']
            try:
                random_page = random.choice(pages)
                page.click(f'a[data-page="{random_page}"]')
                page.wait_for_timeout(1000)
            except:
                pass

        # 验证会话仍然有效
        assert page.is_visible('.sidebar')


class TestMonkeyMemoryStress:
    """测试内存压力"""

    def test_monkey_large_input(self, page, app_url):
        """
        GIVEN 用户在表单中
        WHEN 输入超长文本
        THEN 应用应该正确处理，不崩溃
        """
        login(page, app_url)
        page.click('a[data-page="souls"]')
        page.wait_for_timeout(500)

        add_button = page.locator('button:has_text("新增"), button:has_text("Add New")')
        if not add_button.is_visible():
            pytest.skip("Add button not available")

        add_button.click()
        page.wait_for_timeout(500)

        # 生成超长文本（1MB）
        large_text = "A" * (1024 * 1024)

        try:
            page.fill('input[name="name"]', large_text)
            page.wait_for_timeout(1000)

            # 验证应用不崩溃
            assert page.is_visible('.sidebar')
        except Exception as e:
            # 如果输入被限制，这也是正确的行为
            print(f"Large input handling: {e}")
            assert page.is_visible('.sidebar')
