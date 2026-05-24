# 地狱火测试框架

## 测试理论

### 核心原则

```
┌─────────────────────────────────────────────────────────────────┐
│                      测试金字塔                                    │
│                                                                  │
│                           ▲                                      │
│                          /█\           E2E Tests                │
│                         / █ \         (少量,关键路径)            │
│                        /  █  \                                   │
│                       /───────\                                  │
│                      /█████████\      Integration Tests          │
│                     /███████████\     (各模块交互)                │
│                    /█████████████\                               │
│                   /───────────────\                              │
│                  /████████████████\   Unit Tests                 │
│                 /██████████████████\  (大量,快速,可维护)         │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

| 层级 | 数量 | 运行速度 | 隔离性 | 目的 |
|------|------|----------|--------|------|
| E2E | 少量 | 慢 | 低 | 验证关键用户路径 |
| Integration | 中等 | 中等 | 中等 | 验证模块交互 |
| Unit | 大量 | 快 | 高 | 验证单个函数/方法 |

### 测试策略

1. **测试驱动开发 (TDD)**
   - 先写测试，观察失败
   - 编写最小代码使测试通过
   - 重构优化

2. **快速反馈循环**
   - 单元测试: 开发时运行 (<1秒)
   - 集成测试: 每次提交前运行
   - E2E测试: CI/CD流水线运行

3. **回归保护**
   - 每个Bug修复必须包含复现测试
   - 新功能必须包含测试用例
   - 破坏性更改需要更新所有受影响测试

---

## 测试结构

```
tests/
├── conftest.py              # 共享 fixtures
├── test_models.py           # 模型单元测试
├── test_services.py         # 服务层单元测试
├── test_routes.py           # 路由单元测试
├── test_audit_service.py    # 审计服务专项测试
├── e2e/
│   ├── conftest.py          # Playwright fixtures
│   ├── test_login.py        # 登录流程 E2E
│   ├── test_admin.py        # 管理功能 E2E
│   ├── test_audit.py        # 审计功能 E2E
│   ├── test_soul_flow.py    # 亡魂全流程 E2E
│   └── test_monkey.py       # Monkey/混沌测试
└── README.md                # 本文档
```

---

## 快速开始

### 运行所有测试

```bash
# 单元测试
pytest tests/ -v

# E2E测试 (需要启动服务器)
pytest tests/e2e/ -v

# Monkey测试
pytest tests/e2e/test_monkey.py -v
```

### 运行特定测试

```bash
# 单个文件
pytest tests/test_audit_service.py -v

# 单个测试
pytest tests/e2e/test_audit.py::test_audit_logs_display_in_table -v

# 按标记运行
pytest tests/ -m "e2e" -v
```

---

## 测试.fixture 说明

### 单元测试 Fixtures

| Fixture | 作用域 | 说明 |
|---------|--------|------|
| `app` | function | Flask应用实例，内存数据库 |
| `client` | function | 测试客户端 |

### E2E测试 Fixtures

| Fixture | 作用域 | 说明 |
|---------|--------|------|
| `browser` | session | Playwright Chromium浏览器实例 |
| `page` | function | 新页面上下文 |
| `app_url` | session | 应用URL (http://localhost:5000) |

---

## 测试命名规范

```
test_<模块>_<场景>_<预期行为>

示例:
test_audit_service_query_logs_returns_paginated_results
test_audit_logs_display_in_table
test_monkey_rapid_clicks_does_not_crash
```

---

## 维度覆盖指南

### 1. 功能维度 (Functional)

| 场景 | 测试类型 | 覆盖内容 |
|------|----------|----------|
| 登录 | E2E | 成功/失败/空输入/特殊字符 |
| 亡魂管理 | E2E + Unit | CRUD/状态流转 |
| 审判流程 | E2E | 各状态转换 |
| 审计日志 | E2E + Unit | 查询/筛选/导出 |

### 2. 边界维度 (Boundary)

```python
# 边界值测试示例
- 空字符串 ""
- 超长字符串 (1000+ 字符)
- 特殊字符 <script>alert(1)</script>
- 数字边界 Integer.MAX
- 日期边界 0001-01-01 / 9999-12-31
```

### 3. 错误处理维度 (Error Handling)

| 错误场景 | 预期行为 |
|----------|----------|
| 网络中断 | 显示错误提示，可重试 |
| 无权限访问 | 跳转或显示403 |
| 数据不存在 | 显示404提示 |
| 服务器错误 | 显示500错误页面 |

### 4. 性能维度 (Performance)

| 指标 | 目标 | 测试方法 |
|------|------|----------|
| 页面加载 | <2秒 | Playwright timing |
| API响应 | <500ms | time.time() 测量 |
| 并发用户 | 50+ | 多browser.context |

### 5. 安全维度 (Security)

| 场景 | 测试 |
|------|------|
| XSS | 特殊字符输入，检查无脚本执行 |
| CSRF | Token验证 |
| SQL注入 | ' OR 1=1 等注入测试 |
| 会话管理 | 超时/登出后访问受限资源 |

---

## Monkey/混沌测试策略

### 随机点击

```python
def test_monkey_click_navigation(page, app_url):
    """随机点击导航，验证不崩溃"""
    nav_links = ['dashboard', 'souls', 'trials', 'penalties', 'reincarns', 'users']
    for _ in range(10):
        page.click(f'a[data-page="{random.choice(nav_links)}"]')
```

### 快速操作

```python
def test_monkey_rapid_clicks(page, app_url):
    """20次快速切换页面"""
    for _ in range(20):
        page.click('a[data-page="souls"]')
        page.click('a[data-page="dashboard"]')
        page.click('a[data-page="users"]')
```

### 异常输入

```python
def test_monkey_empty_and_special_chars(page, app_url):
    """特殊字符不导致崩溃"""
    page.fill('input[name="username"]', '<script>alert(1)</script>')
    page.fill('input[name="password"]', '""""')
    # 页面应仍可用
```

---

## 压力测试策略

### 场景1: 并发登录

```python
def test_stress_concurrent_login(page, app_url):
    """50个用户同时登录"""
    import concurrent.futures

    def login_task(i):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            # ... 登录操作
            browser.close()

    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
        futures = [executor.submit(login_task, i) for i in range(50)]
        concurrent.futures.wait(futures)
```

### 场景2: 快速刷新

```python
def test_stress_rapid_page_refresh(page, app_url):
    """100次页面刷新"""
    for i in range(100):
        page.goto(f'{app_url}/')
        page.reload()
```

### 场景3: API并发请求

```python
def test_stress_api_requests(page, app_url):
    """短时间内发送大量API请求"""
    for _ in range(100):
        page.evaluate('fetch("/api/souls").then(r=>r.json())')
```

---

## 回归测试指南

### 新功能添加

```
步骤1: 编写单元测试
  └── test_<module>.py 中添加新功能的单元测试

步骤2: 编写E2E测试
  └── test_e2e/test_<feature>.py 中添加端到端测试

步骤3: 验证测试失败
  └── 确认测试因功能未实现而失败

步骤4: 实现功能
  └── TDD循环

步骤5: 验证所有测试通过
  └── pytest tests/ -v
```

### Bug修复

```
步骤1: 编写复现测试
  └── test_bug_<description>.py

步骤2: 验证测试失败
  └── 确认Bug可复现

步骤3: 修复Bug

步骤4: 验证测试通过
  └── 测试应通过

步骤5: 提交测试 + 修复
  └── 一起提交，确保回归保护
```

### 回归测试套件

```bash
# 完整回归
pytest tests/ -v --tb=short

# 仅关键路径
pytest tests/e2e/test_login.py tests/e2e/test_soul_flow.py -v

# 仅单元测试
pytest tests/test_*.py -v
```

---

## 添加新测试的模板

### 单元测试模板

```python
import pytest

class TestFeatureName:
    """功能名称测试"""

    def test_scenario_one(self, app):
        """场景1: 描述预期行为"""
        # Arrange
        # Act
        # Assert
        pass

    def test_scenario_two(self, app):
        """场景2: 边界条件"""
        pass

    @pytest.mark.parametrize("input,expected", [
        ("", False),
        ("valid", True),
    ])
    def test_parametrized(self, app, input, expected):
        """参数化测试"""
        pass
```

### E2E测试模板

```python
import pytest

def test_feature_flow(page, app_url):
    """功能流程E2E测试"""
    # 1. 访问应用
    page.goto(f'{app_url}/')

    # 2. 登录
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 3. 执行操作
    page.click('a[data-page="target_page"]')
    page.wait_for_timeout(500)

    # 4. 验证结果
    assert page.is_visible('.expected_element')
```

---

## 测试报告

### 查看覆盖率

```bash
pytest tests/ --cov=app --cov-report=html
# 打开 htmlcov/index.html 查看报告
```

### 失败分析

```bash
# 显示局部变量
pytest tests/ -v -l

# 显示完整traceback
pytest tests/ -v --tb=long

# 停在第一个失败
pytest tests/ -x
```

---

## CI/CD集成

```yaml
# .github/workflows/test.yml
name: Test
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run unit tests
        run: pytest tests/test_*.py -v
      - name: Run E2E tests
        run: |
          docker-compose up -d
          pytest tests/e2e/ -v
          docker-compose down
```

---

## 常见问题

### Q: E2E测试找不到元素
A: 添加`wait_for_selector`或`wait_for_timeout`等待元素加载

### Q: 测试间状态污染
A: E2E每个test使用新的page fixture，单元测试使用function级别app fixture

### Q: 并发测试冲突
A: 使用session级别的browser fixture避免冲突

### Q: 随机测试不稳定
A: Monkey测试使用固定seed确保可重现
