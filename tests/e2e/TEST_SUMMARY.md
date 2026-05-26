# E2E 测试套件摘要

## 测试覆盖范围

本项目现在拥有完整的 E2E 测试套件，共计 **144 个测试用例**。

### 测试文件列表

| 测试文件 | 测试数量 | 覆盖功能 |
|---------|---------|---------|
| `test_login.py` | 12 | 登录、登出、会话管理 |
| `test_dashboard.py` | 14 | 工作台、统计数据、待办任务 |
| `test_souls_crud.py` | 18 | 亡魂管理 CRUD 操作 |
| `test_users_crud.py` | 20 | 用户管理 CRUD 操作 |
| `test_audit.py` | 18 | 审计日志、过滤、导出 |
| `test_regression.py` | 15 | 完整生命周期、回归测试 |
| `test_monkey.py` | 20 | Monkey 混沌测试 |
| `test_stress.py` | 12 | 压力测试 |
| `test_admin.py` | 3 | 管理功能 |
| `test_soul_flow.py` | 6 | 亡魂流程 |
| `test_trial_flow.py` | 6 | 审判流程 |

### 测试分类

#### 按测试类型分类

1. **功能测试 (Functional Tests)** - 90+ 个
   - 认证测试
   - CRUD 操作测试
   - 导航测试
   - 表单验证测试

2. **回归测试 (Regression Tests)** - 15 个
   - 完整生命周期测试
   - 国际化测试
   - 审计日志测试

3. **混沌测试 (Monkey Tests)** - 20 个
   - 随机导航测试
   - 边界值测试
   - XSS/SQL 注入测试
   - 快速点击测试

4. **压力测试 (Stress Tests)** - 12 个
   - 快速登录登出
   - 页面切换压力
   - 批量创建
   - 长时间会话

## 测试结果

### 最近运行结果

```
======================== 26 passed in 113.01s ========================
```

所有登录和工作台测试 100% 通过。

### 已知问题

1. **数据库初始化**：测试前需要运行数据库初始化脚本
   ```bash
   python -c "from app import create_app; from app.extensions import db; app = create_app(); app.app_context().push(); db.create_all()"
   ```

2. **Flask 服务器**：测试前需要启动 Flask 服务器
   ```bash
   python run.py
   ```

## 运行测试

### 运行所有测试

```bash
pytest tests/e2e/ -v
```

### 运行特定测试

```bash
# 登录测试
pytest tests/e2e/test_login.py -v

# 工作台测试
pytest tests/e2e/test_dashboard.py -v

# 回归测试
pytest tests/e2e/test_regression.py -v
```

### 运行标记的测试

```bash
# 快速烟雾测试
pytest tests/e2e/ -m smoke

# 跳过慢速测试
pytest tests/e2e/ -m "not slow"
```

## 测试辅助工具

### test_helpers.py

提供以下辅助函数：

- `login(page, app_url, username, password)` - 执行登录
- `logout(page)` - 执行登出
- `navigate_to(page, page_name)` - 导航到指定页面
- `generate_test_soul_name()` - 生成测试亡魂名称
- `generate_test_username()` - 生成测试用户名

## TDD 实践

本项目采用严格的 TDD 流程：

1. **Red（红色）**：先写失败的测试
2. **Green（绿色）**：实现功能使测试通过
3. **Refactor（重构）**：优化代码

## 最佳实践

1. **测试独立性**：每个测试独立运行，不依赖其他测试
2. **清晰命名**：使用描述性的测试名称
3. **GIVEN-WHEN-THEN**：使用标准格式编写测试文档
4. **智能等待**：使用 `wait_for_selector` 而非固定延迟
5. **错误处理**：使用 `try-except` 处理可选功能

## 维护建议

1. **每周**：审查失败的测试
2. **每月**：检查测试覆盖率
3. **每季度**：重构重复代码
4. **每次重构**：更新相关测试

## 贡献指南

添加新测试时：

1. 在对应的测试文件中添加测试
2. 使用 GIVEN-WHEN-THEN 格式
3. 确保测试独立运行
4. 运行完整测试套件验证
5. 更新此文档

## 参考资料

- [测试理论文档](README.md)
- [Pytest 文档](https://docs.pytest.org/)
- [Playwright 文档](https://playwright.dev/python/)
