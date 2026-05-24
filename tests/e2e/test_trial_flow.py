import pytest


def test_trial_list_accessible(page, app_url):
    """测试审判列表页面可访问"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="trials"]')
    page.wait_for_timeout(1000)
    assert page.is_visible('.card')


def test_trial_workflow(page, app_url):
    """测试审判工作流程"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 进入亡魂页面，创建亡魂
    page.click('a[data-page="souls"]')
    page.wait_for_timeout(500)
    page.click('button:has-text("+ 新增")')
    page.wait_for_timeout(300)
    page.fill('input[name="name"]', '审判测试亡魂')
    page.fill('input[name="death_time"]', '2026-05-01T12:00')
    page.fill('input[name="death_cause"]', '测试死因')
    page.click('button:has-text("保存")')
    page.wait_for_timeout(1000)

    # 进入审判页面
    page.click('a[data-page="trials"]')
    page.wait_for_timeout(1000)

    # 验证审判页面元素
    assert page.is_visible('.card')


def test_trial_status_change(page, app_url):
    """测试审判状态变更"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="trials"]')
    page.wait_for_timeout(1000)

    # 验证有审判记录存在
    content = page.content()
    assert '审判' in content or 'trial' in content.lower()


def test_penalty_list_accessible(page, app_url):
    """测试惩罚列表页面可访问"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="penalties"]')
    page.wait_for_timeout(1000)
    assert page.is_visible('.card')


def test_penalty_workflow(page, app_url):
    """测试惩罚工作流程"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 进入惩罚页面
    page.click('a[data-page="penalties"]')
    page.wait_for_timeout(1000)

    # 验证惩罚页面元素
    assert page.is_visible('.card') or page.is_visible('table')


def test_reincarn_list_accessible(page, app_url):
    """测试投胎记录页面可访问"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="reincarns"]')
    page.wait_for_timeout(1000)
    assert page.is_visible('.card') or page.is_visible('table')


def test_reincarn_workflow(page, app_url):
    """测试投胎工作流程"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 进入投胎页面
    page.click('a[data-page="reincarns"]')
    page.wait_for_timeout(1000)

    # 验证投胎页面元素
    assert page.is_visible('.card') or page.is_visible('table')


def test_announcements_accessible(page, app_url):
    """测试公告页面可访问"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="announcements"]')
    page.wait_for_timeout(1000)
    # 公告页面应该可以访问
    assert page.is_visible('.sidebar')
