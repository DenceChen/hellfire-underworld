# E2E 测试文档

地府管理系统 E2E（End-to-End）测试套件的完整文档。

## 目录

- [测试分层策略](#测试分层策略)
- [命名规范](#命名规范)
- [数据管理策略](#数据管理策略)
- [回归测试流程](#回归测试流程)
- [新功能测试清单](#新功能测试清单)
- [运行测试](#运行测试)
- [调试指南](#调试指南)

## 测试分层策略

本项目采用经典的测试金字塔模型，分为以下层次：

```
        /\
       /  \      E2E 测试 (少量)
      /____\
     /      \    集成测试 (适量)
    /________\
   /          \  单元测试 (大量)
  /____________\
```

### E2E 测试定位

- **目标**：验证关键用户流程和系统集成
- **范围**：用户可见的核心功能
- **特点**：
  - 模拟真实用户操作
  - 测试完整的前后端交互
  - 运行成本高，维护成本高
  - 提供最高的业务价值保证

### 测试文件组织

```
tests/e2e/
├── conftest.py           # Pytest fixtures 和配置
├── test_helpers.py       # 测试辅助函数
├── test_login.py         # 认证模块测试
├── test_dashboard.py     # 工作台测试
├── test_souls_crud.py    # 亡魂管理 CRUD 测试
├── test_users_crud.py    # 用户管理 CRUD 测试
├── test_audit.py         # 审计日志测试
├── test_regression.py    # 回归测试套件
├── test_monkey.py        # Monkey 混沌测试
└── test_stress.py        # 压力测试
```

## 命名规范

### 测试类命名

使用描述性的类名组织相关测试：

```python
class TestLoginSuccess:      # 测试成功登录场景
class TestLoginFailure:      # 测试登录失败场景
class TestLoginEdgeCases:    # 测试登录边界情况
class TestDashboardStats:    # 测试工作台统计功能
```

### 测试方法命名

使用 `test_` 前缀，描述性名称：

```python
def test_login_success(self, page, app_url):
    """
    GIVEN 用户在登录页面
    WHEN 输入正确的凭据
    THEN 应成功登录并显示主界面
    """
```

#### 命名模式

- `test_<功能>_<场景>`: `test_login_success`
- `test_<功能>_<操作>_<结果>`: `test_souls_create_validation`
- `test_<模块>_<具体功能>`: `test_dashboard_loads_stats`

### GIVEN-WHEN-THEN 格式

所有测试都应该使用 GIVEN-WHEN-THEN 格式的文档字符串：

```python
def test_example(page, app_url):
    """
    GIVEN 描述初始条件
    WHEN 描述被测试的操作
    THEN 描述预期结果
    """
```

## 数据管理策略

### 测试数据原则

1. **独立性**：每个测试应该独立运行，不依赖其他测试的状态
2. **可重复性**：测试应该可以重复运行，结果一致
3. **隔离性**：测试之间不应该共享数据状态

### 数据清理策略

```python
# 方法1：每个测试后清理
@pytest.fixture(autouse=True)
def cleanup_after_test():
    yield
    # 清理代码
    db.session.rollback()

# 方法2：使用事务回滚
@pytest.fixture
def clean_db():
    db.session.begin_nested()
    yield
    db.session.rollback()

# 方法3：使用测试专用数据库
@pytest.fixture(scope='session')
def test_db():
    # 使用 :memory: SQLite 数据库
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    db.create_all()
    yield
    db.drop_all()
```

### 测试数据生成

使用辅助函数生成唯一测试数据：

```python
from test_helpers import generate_test_soul_name, generate_test_username

def test_create_unique_soul(page, app_url):
    test_name = generate_test_soul_name()  # 生成唯一名称
    # 使用 test_name 创建测试数据
```

### 数据库状态管理

```python
# conftest.py
@pytest.fixture(scope='session')
def test_database():
    """初始化测试数据库"""
    app = create_app(testing=True)
    with app.app_context():
        db.create_all()
        # 创建基础测试数据
        create_test_roles()
        create_test_admin_user()
        yield app
        db.drop_all()
```

## 回归测试流程

### 回归测试目的

确保新代码变更没有破坏现有功能。

### 触发条件

1. 代码提交前
2. 合并到主分支前
3. 发布新版本前
4. 重大重构后

### 回归测试步骤

```bash
# 1. 更新测试依赖
pip install -r requirements-test.txt

# 2. 确保测试环境准备就绪
python tests/setup_test_env.py

# 3. 运行完整回归测试套件
pytest tests/e2e/test_regression.py -v

# 4. 查看测试报告
pytest tests/e2e/test_regression.py --html=report.html
```

### 回归测试覆盖

test_regression.py 包含：

- **完整生命周期测试**：登录→工作台→CRUD→登出
- **国际化测试**：中英文切换
- **审计日志测试**：操作记录完整性
- **导航状态测试**：前后导航、状态保持
- **会话管理测试**：超时处理、多标签页
- **数据完整性测试**：持久化、并发更新
- **错误处理测试**：网络错误、无效URL
- **权限测试**：管理员权限验证
- **性能回归测试**：页面加载时间

## 新功能测试清单

在添加新功能时，使用此清单确保测试覆盖：

### 基础功能

- [ ] 页面可以正常访问
- [ ] 页面在所有支持的浏览器中显示正常
- [ ] 页面响应式设计在不同视口尺寸下正常
- [ ] 页面加载时间在可接受范围内

### 输入验证

- [ ] 必填字段验证
- [ ] 数据类型验证
- [ ] 数据长度验证
- [ ] 特殊字符处理
- [ ] XSS 防护
- [ ] SQL 注入防护

### 功能测试

- [ ] 创建操作成功
- [ ] 读取操作显示正确数据
- [ ] 更新操作保存成功
- [ ] 删除操作确认机制
- [ ] 列表分页正常
- [ ] 搜索/过滤功能

### 边界情况

- [ ] 空数据状态显示
- [ ] 超大数据集处理
- [ ] 网络错误处理
- [ ] 并发操作处理
- [ ] 权限限制生效

### 集成测试

- [ ] API 调用成功
- [ ] 数据正确保存到数据库
- [ ] 审计日志正确记录
- [ ] 缓存正确更新

### E2E 流程

- [ ] 完整用户流程可执行
- [ ] 与其他模块集成正常
- [ ] 导航流程顺畅

## 运行测试

### 运行所有 E2E 测试

```bash
pytest tests/e2e/ -v
```

### 运行特定测试文件

```bash
pytest tests/e2e/test_login.py -v
pytest tests/e2e/test_dashboard.py -v
```

### 运行特定测试类

```bash
pytest tests/e2e/test_login.py::TestLoginSuccess -v
```

### 运行特定测试方法

```bash
pytest tests/e2e/test_login.py::TestLoginSuccess::test_login_success -v
```

### 使用标记运行测试

```bash
# 运行标记为 smoke 的测试
pytest tests/e2e/ -m smoke

# 运行除 slow 外的所有测试
pytest tests/e2e/ -m "not slow"
```

### 并行运行测试

```bash
# 使用 pytest-xdist 并行运行
pytest tests/e2e/ -n auto
```

### 生成测试报告

```bash
# HTML 报告
pytest tests/e2e/ --html=report.html --self-contained-html

# JUnit XML 报告（用于 CI）
pytest tests/e2e/ --junitxml=report.xml
```

### 调试模式

```bash
# 失败时进入 pdb 调试器
pytest tests/e2e/ --pdb

# 失败时打开浏览器窗口（非 headless）
pytest tests/e2e/ --headed
```

## 调试指南

### 常见问题

#### 1. 测试超时

**症状**: `TimeoutError: Timeout 5000ms exceeded`

**解决方案**:
- 增加等待时间
- 使用更精确的选择器
- 检查网络延迟

```python
# 不要使用固定延迟
page.wait_for_timeout(5000)

# 使用条件等待
page.wait_for_selector('.sidebar', timeout=10000)
```

#### 2. 元素未找到

**症状**: `Element was not found`

**解决方案**:
- 验证选择器正确
- 等待元素加载
- 检查元素是否在 iframe 中

```python
# 使用更灵活的选择器
button = page.locator('button').filter(has_text="提交")
button.click()
```

#### 3. 测试间数据污染

**症状**: 测试单独通过，批量运行失败

**解决方案**:
- 确保每个测试独立
- 使用事务回滚
- 生成唯一的测试数据

```python
def test_unique_data():
    unique_name = f"test_{int(time.time())}"
    # 使用 unique_name
```

#### 4. Flask 服务器未运行

**症状**: `Connection refused`

**解决方案**:
```bash
# 在运行测试前启动服务器
python run.py

# 或使用测试配置自动启动
# 在 conftest.py 中添加 fixture
```

### 调试技巧

#### 1. 使用 print 调试

```python
def test_example(page, app_url):
    page.goto(app_url)
    print(f"Current URL: {page.url}")
    print(f"Page title: {page.title()}")
```

#### 2. 暂停测试执行

```python
def test_example(page, app_url):
    page.goto(app_url)
    page.pause()  # 暂停并打开 Playwright Inspector
```

#### 3. 截图保存

```python
def test_example(page, app_url):
    page.goto(app_url)
    page.screenshot(path='screenshot.png')
```

#### 4. 可视化运行

```bash
# 非无头模式运行
pytest tests/e2e/test_login.py -s --headed
```

### 性能分析

```bash
# 使用 pytest-profiling 分析性能
pytest tests/e2e/ --profile

# 查看最慢的测试
pytest tests/e2e/ --durations=10
```

## 最佳实践

### 1. Page Object Model

将页面选择器和操作封装为类：

```python
class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.submit_button = page.locator('button[type="submit"]')

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.submit_button.click()
```

### 2. 等待策略

优先使用智能等待而非固定延迟：

```python
# 好的做法
page.wait_for_selector('.result')
page.wait_for_load_state('networkidle')

# 避免
page.wait_for_timeout(5000)
```

### 3. 选择器稳定性

使用稳定的选择器：

```python
# 好的选择器
page.locator('[data-testid="submit-button"]')
page.locator('#login-form')

# 避免使用
page.locator('div > div:nth-child(3) > button')
```

### 4. 测试独立性

每个测试应该能够独立运行：

```python
def test_scenario_1(page, app_url):
    login(page, app_url)  # 每个测试自己登录
    # 测试代码...

def test_scenario_2(page, app_url):
    login(page, app_url)  # 不依赖 test_scenario_1
    # 测试代码...
```

## CI/CD 集成

### GitHub Actions 示例

```yaml
name: E2E Tests

on: [push, pull_request]

jobs:
  e2e:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install -r requirements-test.txt
      - name: Run E2E tests
        run: pytest tests/e2e/ -v --junitxml=report.xml
      - name: Upload results
        uses: actions/upload-artifact@v2
        if: always()
        with:
          name: test-results
          path: report.xml
```

## 维护建议

### 定期维护任务

1. **每周**：审查失败的测试，更新不稳定的测试
2. **每月**：检查测试覆盖率，添加缺失的测试
3. **每季度**：重构重复代码，优化测试性能
4. **每次重构**：更新相关测试

### 测试健康度监控

关注以下指标：

- 测试通过率（目标：> 95%）
- 测试执行时间（目标：< 10分钟）
- 不稳定测试比例（目标：< 5%）
- 测试覆盖率（目标：关键路径 100%）

## 参考资料

- [Pytest 文档](https://docs.pytest.org/)
- [Playwright for Python](https://playwright.dev/python/)
- [Python Testing Best Practices](https://docs.python-guide.org/writing/tests/)
