# 地府管理系统 · 幽冥殿堂 (Underworld Management System)

基于中国传统神话"十殿阎罗"体系构建的完整地府办公管理系统。UI 采用"幽冥殿堂"中式暗黑主题，以朱砂红、青铜金、墨色为核心配色。

## 功能特性

### 角色体系 (27个预置角色)

| 层级 | 角色 |
|------|------|
| 最高 | 酆都大帝 |
| 五方鬼帝 | 东方/南方/西方/北方/中央鬼帝 |
| 十殿阎罗 | 秦广王、楚江王、宋帝王、五官王、阎罗王、卞城王、泰山王、都市王、平等王、转轮王 |
| 审判层 | 判官、典籍官 |
| 执行层 | 黑白无常、牛头马面、孟婆、日夜游神 |
| 地方官 | 城隍、土地神 |
| 其他 | 钟馗、鬼卒/夜叉、系统管理员 |

### 核心功能

- **亡魂管理** - 从勾魂到投胎的完整生命周期
- **审判流程** - 初审(判官) → 终审(阎王)
- **刑罚执行** - 15种地狱惩罚
- **投胎系统** - 孟婆消忆 → 转轮王分配六道
- **人员管理** - 角色权限控制
- **工作台** - 数据统计与待办任务
- **公告系统** - 系统通知
- **审计日志** - 操作审计追踪，支持过滤与导出
- **国际化** - 中英文切换

## 技术栈

- **后端**: Python 3.11 + Flask + SQLAlchemy + Flask-Login
- **前端**: HTML5 + Vanilla JavaScript (SPA) + CSS3
- **UI 主题**: "幽冥殿堂" 中式暗黑主题（朱砂红/青铜金/墨色）
- **数据库**: SQLite + bcrypt 密码加密
- **测试**: pytest + pytest-flask + Playwright E2E

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
python init_db.py
```

### 3. 启动服务

```bash
python run.py
```

访问 http://localhost:5000

### 4. 默认账户

| 用户名 | 密码 | 角色 |
|--------|------|------|
| admin | password123 | 酆都大帝 |
| baiwuchang | password123 | 白无常 |
| heiwuchang | password123 | 黑无常 |
| mengpo | password123 | 孟婆 |
| zhongkui | password123 | 钟馗 |
| judge001 | password123 | 首席判官 |
| qinguang | password123 | 秦广王 |
| zhuanlun | password123 | 转轮王 |

## 项目结构

```
地狱火/
├── app/
│   ├── __init__.py          # Flask 应用工厂
│   ├── config.py            # 配置
│   ├── extensions.py       # Flask 扩展
│   ├── models/             # 数据模型
│   │   ├── role.py         # 角色
│   │   ├── user.py         # 用户
│   │   ├── soul.py         # 亡魂
│   │   ├── trial.py        # 审判
│   │   ├── penalty.py      # 刑罚
│   │   ├── reincarn.py     # 投胎
│   │   └── announcement.py # 公告
│   ├── services/            # 业务逻辑
│   ├── routes/              # API 路由
│   └── static/              # 前端资源
│       ├── css/style.css   # 幽冥殿堂主题
│       ├── index.html
│       └── js/
│           ├── api.js      # API 客户端
│           ├── app.js      # SPA 主应用
│           └── audit.js    # 审计日志管理
├── tests/                   # 测试
│   ├── conftest.py          # 单元测试 fixtures
│   ├── test_models.py
│   ├── test_services.py
│   ├── test_routes.py
│   ├── test_audit_service.py
│   └── e2e/                # 端到端测试
│       ├── conftest.py     # Playwright fixtures
│       ├── test_login.py
│       ├── test_dashboard.py
│       ├── test_souls_crud.py
│       ├── test_users_crud.py
│       ├── test_audit.py
│       ├── test_monkey.py  # Monkey 混沌测试
│       ├── test_stress.py  # 压力测试
│       ├── test_regression.py # 回归测试
│       └── README.md       # 测试理论文档
├── docs/                    # 文档
│   ├── specs/              # 设计规格书
│   └── plans/              # 实施计划
├── requirements.txt
├── init_db.py
└── run.py
```

## 测试

### 运行所有测试

```bash
# 单元测试
PYTHONPATH=. pytest tests/test_models.py tests/test_services.py tests/test_routes.py -v

# E2E 测试 (需要先启动服务器)
python run.py &
PYTHONPATH=. pytest tests/e2e/ -v
```

### 测试结果

```
✅ 9 单元测试通过
✅ 6 E2E 测试通过
```

## API 端点

### 认证
- `POST /api/auth/login` - 登录
- `POST /api/auth/logout` - 登出
- `GET /api/auth/me` - 当前用户

### 亡魂
- `GET /api/souls` - 亡魂列表
- `POST /api/souls` - 创建亡魂
- `GET /api/souls/:id` - 亡魂详情
- `PUT /api/souls/:id` - 更新亡魂
- `DELETE /api/souls/:id` - 删除亡魂
- `POST /api/souls/:id/advance` - 推进流程

### 审判
- `GET /api/trials` - 审判列表
- `POST /api/trials` - 创建审判
- `POST /api/trials/:id/verdict` - 提交判决

### 刑罚
- `GET /api/penalties` - 刑罚列表
- `POST /api/penalties` - 创建刑罚
- `POST /api/penalties/:id/execute` - 执行刑罚
- `POST /api/penalties/:id/complete` - 完成刑罚

### 投胎
- `GET /api/reincarns` - 投胎列表
- `POST /api/reincarns` - 创建投胎
- `POST /api/reincarns/:id/forget` - 执行消忆
- `POST /api/reincarns/:id/reincarnate` - 执行投胎

### 用户
- `GET /api/users` - 用户列表
- `POST /api/users` - 创建用户
- `GET /api/users/:id` - 用户详情
- `PUT /api/users/:id` - 更新用户
- `DELETE /api/users/:id` - 删除用户

### 审计日志
- `GET /api/audit/logs` - 审计日志列表（支持过滤）
- `GET /api/audit/logs/:id` - 日志详情
- `GET /api/audit/stats` - 审计统计

### 工作台
- `GET /api/dashboard/stats` - 统计数据
- `GET /api/dashboard/pending` - 待办任务

## 亡魂流程

```
勾魂 → 登记 → 初审 → 终审 → 判刑 → 服刑 → 消忆 → 投胎
  │        │       │       │       │       │       │       │
黑白无常  鬼卒    判官   阎王   判官   牛头马面 孟婆   转轮王
```

## 六道轮回

- 天人道 (Deva)
- 人道 (Human)
- 阿修罗道 (Asura)
- 畜生道 (Animal)
- 饿鬼道 (Hungry Ghost)
- 地狱道 (Hell)

## 开发团队

本项目使用 Agent Team 并行开发，TDD 驱动：
- **PM** - 项目管理，代码审查，文档维护
- **frontend-dev** - 前端 UI 优化与验证
- **backend-dev** - 后端 API 修复与优化
- **tester** - E2E 测试、Monkey 测试、压力测试、回归测试

## 许可证

MIT License
