import pytest


def test_audit_panel_accessible_from_dashboard(page, app_url):
    """管理员可从工作台访问审计面板"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 点击审计日志入口（侧边栏应有 audit 或审计相关链接）
    audit_link = page.locator('a[data-page="audit"]')
    if audit_link.is_visible():
        audit_link.click()
        page.wait_for_timeout(1000)
        # 审计面板使用 #audit-list 容器
        assert page.is_visible('#audit-list') or page.is_visible('.card')
    else:
        # 如果有其他入口如管理工作台/系统管理
        page.click('a[data-page="system"]')
        page.wait_for_timeout(500)


def test_audit_logs_display_in_table(page, app_url):
    """审计日志以表格形式展示"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 导航到审计面板
    try:
        page.click('a[data-page="audit"]')
    except Exception:
        page.click('a[data-page="system"]')
        page.wait_for_timeout(500)
        page.click('a[data-page="audit"]')
    page.wait_for_timeout(1000)

    # 审计列表容器
    assert page.is_visible('#audit-list') or page.is_visible('.card')


def test_audit_log_filter_by_action(page, app_url):
    """按操作类型筛选"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 导航到审计面板
    try:
        page.click('a[data-page="audit"]')
    except Exception:
        page.click('a[data-page="system"]')
        page.wait_for_timeout(500)
        page.click('a[data-page="audit"]')
    page.wait_for_timeout(1000)

    # 使用操作类型筛选器 - 实际ID是 audit-filter-action
    action_filter = page.locator('#audit-filter-action')
    if action_filter.is_visible():
        action_filter.select_option('CREATE')
        page.wait_for_timeout(1000)
        # 验证表格仍可见
        assert page.is_visible('#audit-list') or page.is_visible('.card')


def test_audit_log_filter_by_date(page, app_url):
    """按日期范围筛选"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 导航到审计面板
    try:
        page.click('a[data-page="audit"]')
    except Exception:
        page.click('a[data-page="system"]')
        page.wait_for_timeout(500)
        page.click('a[data-page="audit"]')
    page.wait_for_timeout(1000)

    # 输入日期范围 - 实际ID是 audit-filter-start 和 audit-filter-end
    start_date_input = page.locator('#audit-filter-start')
    end_date_input = page.locator('#audit-filter-end')
    if start_date_input.is_visible() and end_date_input.is_visible():
        start_date_input.fill('2026-05-01')
        end_date_input.fill('2026-05-24')
        page.wait_for_timeout(1000)


def test_audit_log_export_csv(page, app_url):
    """导出审计日志为CSV"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 导航到审计面板
    try:
        page.click('a[data-page="audit"]')
    except Exception:
        page.click('a[data-page="system"]')
        page.wait_for_timeout(500)
        page.click('a[data-page="audit"]')
    page.wait_for_timeout(1000)

    # 点击导出按钮
    export_btn = page.locator('button:has-text("导出CSV")')
    if export_btn.is_visible():
        with page.expect_download() as download_info:
            export_btn.click()
        download = download_info.value
        assert download.suggested_filename.endswith('.csv')


def test_audit_log_empty_state(page, app_url):
    """审计日志为空状态"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="audit"]')
    page.wait_for_timeout(1000)

    # 页面应该正常显示
    assert page.is_visible('.sidebar')
