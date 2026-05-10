# 地府管理系统 (Underworld Management System) - 设计规格书

**版本**: 1.0
**日期**: 2026-05-10
**状态**: 已审核

---

## 1. 项目概述

### 1.1 项目背景

本项目旨在构建一个完整的"地府管理系统"，模拟中国传统神话中的阴间官僚体系。系统支持多角色协同工作，覆盖从亡魂入地府到投胎转世的完整生命周期管理。

### 1.2 系统目标

- 实现亡魂从勾魂到投胎的全流程管理
- 支持多角色（20+种地府官职）的权限分级管理
- 提供直观的 Web 界面和完整的端到端测试保障
- 基于 SQLite 的轻量级部署，开箱即用

### 1.3 技术栈

| 层级 | 技术选型 | 说明 |
|------|---------|------|
| 前端 | HTML5 + JavaScript | 响应式 SPA 设计，无框架依赖 |
| 后端 | Python 3.11 + Flask | 轻量级 Web 框架 |
| ORM | SQLAlchemy | 数据库抽象层 |
| 数据库 | SQLite | 零配置嵌入式数据库 |
| 认证 | Flask-Login + bcrypt | 会话管理 + 密码哈希 |
| 测试 | pytest + Playwright | 单元测试 + E2E 浏览器测试 |

---

## 2. 系统架构

### 2.1 分层架构

```
┌─────────────────────────────────────────────────────────────┐
│                    Browser (HTML5 + JS)                      │
│   ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐ │
│   │   登录页  │  │  工作台   │  │  业务页   │  │  管理页  │ │
│   └──────────┘  └──────────┘  └──────────┘  └─────────┘ │
└────────────────────────────┬────────────────────────────────┘
                             │ HTTP REST API (JSON)
┌────────────────────────────▼────────────────────────────────┐
│                    Flask Application                          │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                  Blueprints (路由模块化)              │    │
│  │  auth/  soul/  trial/  penalty/  reincarn/  user/    │    │
│  └─────────────────────────────────────────────────────┘    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                    Service Layer                     │    │
│  │  AuthService  SoulService  TrialService  ...        │    │
│  └─────────────────────────────────────────────────────┘    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                 SQLAlchemy ORM                        │    │
│  │  User  Soul  Trial  Penalty  Reincarn  Role        │    │
│  └─────────────────────────────────────────────────────┘    │
└────────────────────────────┬────────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────────┐
│                        SQLite DB                             │
│  underworld.db                                        │
│  users | roles | souls | trials | penalties | reincarns    │
│  announcements | schedules | performance_records            │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 项目目录结构

```
地狱火/
├── app/
│   ├── __init__.py          # Flask 应用工厂
│   ├── config.py             # 配置管理
│   ├── models/               # 数据模型
│   │   ├── __init__.py
│   │   ├── user.py           # 用户模型
│   │   ├── role.py           # 角色模型
│   │   ├── soul.py           # 亡魂模型
│   │   ├── trial.py          # 审判模型
│   │   ├── penalty.py        # 刑罚模型
│   │   ├── reincarn.py       # 投胎模型
│   │   └── announcement.py   # 公告模型
│   ├── services/             # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── soul_service.py
│   │   ├── trial_service.py
│   │   ├── penalty_service.py
│   │   ├── reincarn_service.py
│   │   └── user_service.py
│   ├── routes/               # 路由层 (Blueprints)
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── souls.py
│   │   ├── trials.py
│   │   ├── penalties.py
│   │   ├── reincarns.py
│   │   ├── users.py
│   │   ├── dashboard.py
│   │   └── announcements.py
│   ├── static/                # 静态资源
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │   │   ├── app.js         # 主应用逻辑
│   │   │   ├── api.js         # API 客户端
│   │   │   ├── auth.js        # 认证模块
│   │   │   ├── dashboard.js   # 工作台模块
│   │   │   ├── souls.js       # 亡魂管理模块
│   │   │   ├── trials.js      # 审判模块
│   │   │   ├── penalties.js   # 刑罚模块
│   │   │   ├── reincarns.js   # 投胎模块
│   │   │   └── users.js       # 人员管理模块
│   │   └── pages/             # HTML 页面
│   │       ├── login.html
│   │       ├── dashboard.html
│   │       ├── souls.html
│   │       ├── trials.html
│   │       ├── penalties.html
│   │       ├── reincarns.html
│   │       ├── users.html
│   │       └── announcements.html
│   └── templates/              # Jinja2 模板 (备用)
│       └── base.html
├── tests/                      # 测试目录
│   ├── __init__.py
│   ├── conftest.py            # pytest 配置
│   ├── test_models.py         # 模型单元测试
│   ├── test_services.py       # 服务层单元测试
│   ├── test_routes.py         # 路由层测试
│   └── e2e/                   # 端到端测试
│       ├── conftest.py        # Playwright 配置
│       ├── test_login.py      # 登录流程测试
│       ├── test_soul_flow.py  # 亡魂全流程测试
│       └── test_admin.py      # 管理员功能测试
├── docs/                       # 文档
│   └── specs/                 # 设计规格书
│       └── 2026-05-10-underworld-management-system-design.md
├── migrations/                 # 数据库迁移
├── requirements.txt           # Python 依赖
├── run.py                     # 应用入口
├── init_db.py                 # 数据库初始化脚本
└── README.md                  # 项目说明文档
```

---

## 3. 数据模型

### 3.1 实体关系图 (ER Diagram)

```
┌──────────────┐       ┌──────────────┐       ┌──────────────┐
│    Role      │       │    User      │       │    Soul      │
├──────────────┤       ├──────────────┤       ├──────────────┤
│ id (PK)      │──┐    │ id (PK)      │       │ id (PK)      │
│ name         │  │    │ username     │───────│ captured_by  │
│ permissions  │  │    │ password     │       │ registered_by│
│ region_scope │  │    │ role_id (FK) │───┐   │ name         │
│ description  │  │    │ full_name    │   │   │ death_time   │
└──────────────┘  │    │ region       │   │   │ death_cause  │
                  │    │ status       │   │   │ hometown     │
                  │    │ created_at   │   │   │ current_step │
                  │    └──────────────┘   │   │ status       │
                  │                       │   │ created_at   │
                  │                       │   └──────────────┘
                  │                       │          │
                  │                       │          │
┌──────────────┐  │    ┌──────────────┐   │   ┌──────┴──────┐
│ SoulFlowStep │  │    │    Trial     │   │   │   Trial     │
├──────────────┤  │    ├──────────────┤   │   ├──────────────┤
│ id (PK)      │  │    │ id (PK)      │◀──┘   │ soul_id(FK) │
│ name         │  │    │ soul_id (FK) │       │ judge_id(FK)│
│ order_num    │  │    │ judge_id(FK) │       │ trial_type  │
│ description  │  │    │ trial_type   │       │ verdict     │
└──────────────┘  │    │ evidence     │       │ sentence    │
                  │    │ verdict      │       │ notes       │
                  │    │ sentence     │       │ status      │
                  │    │ status       │       │ created_at  │
                  │    │ created_at   │       └──────────────┘
                  │    └──────────────┘              │
                  │           │                       │
                  │     ┌─────┴─────┐                 │
                  │     ▼           ▼                 │
                  │ ┌───────────┐ ┌───────────┐        │
                  │ │ Penalty   │ │ Reincarn  │        │
                  │ ├───────────┤ ├───────────┤        │
                  │ │ id (PK)   │ │ id (PK)   │        │
                  │ │ soul_id   │ │ soul_id   │        │
                  │ │ type      │ │ forget_drink│      │
                  │ │ duration  │ │ destination│       │
                  │ │ start_date│ │ six_realms│        │
                  │ │ status    │ │ status    │        │
                  │ │ exec_by   │ │ handled_by│        │
                  │ └───────────┘ └───────────┘        │
                  │                                   │
                  │    ┌──────────────────────────┐   │
                  └───▶│    Announcement           │◀──┘
                       ├──────────────────────────┤
                       │ id (PK)                  │
                       │ title                    │
                       │ content                  │
                       │ priority                 │
                       │ target_roles (JSON)      │
                       │ created_by (FK)         │
                       │ created_at               │
                       └──────────────────────────┘
```

### 3.2 数据表定义

#### 3.2.1 Roles (角色表)

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 角色ID |
| name | VARCHAR(50) | NOT NULL, UNIQUE | 角色名称 |
| permissions | JSON | NOT NULL | 权限列表 |
| region_scope | VARCHAR(100) | DEFAULT 'all' | 管辖范围 |
| description | TEXT | | 角色描述 |
| created_at | DATETIME | DEFAULT NOW | 创建时间 |

**预置角色（20种）：**

```json
[
  {"name": "酆都大帝", "scope": "all", "level": 1},
  {"name": "东方鬼帝", "scope": "east", "level": 2},
  {"name": "南方鬼帝", "scope": "south", "level": 2},
  {"name": "西方鬼帝", "scope": "west", "level": 2},
  {"name": "北方鬼帝", "scope": "north", "level": 2},
  {"name": "中央鬼帝", "scope": "center", "level": 2},
  {"name": "秦广王", "scope": "hall_1", "level": 3},
  {"name": "楚江王", "scope": "hall_2", "level": 3},
  {"name": "宋帝王", "scope": "hall_3", "level": 3},
  {"name": "五官王", "scope": "hall_4", "level": 3},
  {"name": "阎罗王", "scope": "hall_5", "level": 3},
  {"name": "卞城王", "scope": "hall_6", "level": 3},
  {"name": "泰山王", "scope": "hall_7", "level": 3},
  {"name": "都市王", "scope": "hall_8", "level": 3},
  {"name": "平等王", "scope": "hall_9", "level": 3},
  {"name": "转轮王", "scope": "hall_10", "level": 3},
  {"name": "判官", "scope": "hall_*", "level": 4},
  {"name": "黑白无常", "scope": "all", "level": 5},
  {"name": "牛头马面", "scope": "all", "level": 5},
  {"name": "孟婆", "scope": "all", "level": 5},
  {"name": "鬼卒/夜叉", "scope": "local", "level": 6},
  {"name": "典籍官", "scope": "all", "level": 4},
  {"name": "日夜游神", "scope": "all", "level": 5},
  {"name": "城隍", "scope": "city", "level": 4},
  {"name": "土地神", "scope": "village", "level": 5},
  {"name": "钟馗", "scope": "all", "level": 4},
  {"name": "系统管理员", "scope": "system", "level": 0}
]
```

#### 3.2.2 Users (用户表)

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 用户ID |
| username | VARCHAR(50) | NOT NULL, UNIQUE | 用户名 |
| password | VARCHAR(255) | NOT NULL | bcrypt 哈希 |
| role_id | INTEGER | FK → roles.id | 角色 |
| full_name | VARCHAR(100) | NOT NULL | 真实姓名 |
| region | VARCHAR(100) | | 所属区域 |
| status | VARCHAR(20) | DEFAULT 'active' | 状态 |
| last_login | DATETIME | | 最后登录 |
| created_at | DATETIME | DEFAULT NOW | 创建时间 |

#### 3.2.3 Souls (亡魂表)

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 亡魂ID |
| name | VARCHAR(100) | NOT NULL | 姓名 |
| death_time | DATETIME | NOT NULL | 死亡时间 |
| death_cause | VARCHAR(100) | | 死因 |
| hometown | VARCHAR(200) | | 籍贯 |
| identity_number | VARCHAR(50) | | 阳间身份证 |
| captured_by | INTEGER | FK → users.id | 勾魂者 |
| registered_by | INTEGER | FK → users.id | 登记者 |
| current_step | VARCHAR(50) | NOT NULL | 当前流程步骤 |
| status | VARCHAR(20) | DEFAULT 'pending' | 状态 |
| description | TEXT | | 备注 |
| created_at | DATETIME | DEFAULT NOW | 创建时间 |
| updated_at | DATETIME | | 更新时间 |

**Soul Status 枚举：** `pending`, `under_trial`, `under_penalty`, `awaiting_reincarnation`, `reincarnated`, `trapped`

**Soul Steps 枚举（标准流程）：**
1. `captured` - 勾魂
2. `registered` - 登记
3. `pre_trial` - 初审（判官）
4. `final_trial` - 终审（阎王）
5. `sentenced` - 判刑
6. `under_penalty` - 服刑
7. `forget_drink` - 消忆（孟婆）
8. `reincarnated` - 投胎

#### 3.2.4 Trials (审判表)

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 审判ID |
| soul_id | INTEGER | FK → souls.id, NOT NULL | 亡魂 |
| trial_type | VARCHAR(20) | NOT NULL | 审判类型 |
| judge_id | INTEGER | FK → users.id | 主审官 |
| evidence | TEXT | | 证据记录 |
| verdict | VARCHAR(50) | | 判决结果 |
| sentence | TEXT | | 量刑建议 |
| notes | TEXT | | 审判备注 |
| status | VARCHAR(20) | DEFAULT 'pending' | 状态 |
| created_at | DATETIME | DEFAULT NOW | 创建时间 |
| updated_at | DATETIME | | 更新时间 |

**Trial Types：** `pre_trial` (初审), `final_trial` (终审), `appeal` (上诉)

**Verdicts：** `innocent` (无罪), `minor_sin` (小罪), `medium_sin` (中罪), `major_sin` (大罪), `grave_sin` (重罪)

#### 3.2.5 Penalties (刑罚表)

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 刑罚ID |
| soul_id | INTEGER | FK → souls.id, NOT NULL | 亡魂 |
| penalty_type | VARCHAR(50) | NOT NULL | 刑罚类型 |
| duration_days | INTEGER | | 刑期(天) |
| start_date | DATE | | 开始日期 |
| end_date | DATE | | 结束日期 |
| status | VARCHAR(20) | DEFAULT 'pending' | 状态 |
| executed_by | INTEGER | FK → users.id | 执行者 |
| notes | TEXT | | 执行备注 |
| created_at | DATETIME | DEFAULT NOW | 创建时间 |
| updated_at | DATETIME | | 更新时间 |

**Penalty Types（八热地狱 + 八寒地狱等）：**
- 热地狱：`活大地狱`, `黑绳大地狱`, `肉虫大地狱`, `叫唤大地狱`, `大叫唤大地狱`, `枉死大地狱`, `炙热大地狱`, `碓捣大地狱`
- 寒地狱：`唇冻大地狱`, `啤裂大地狱`, `焦热大地狱`, `大焦热大地狱`, `bfut母离大地狱`, `虎狼地狱`, `寒冰地狱`, `饥饿地狱`
- 其他：`油锅地狱`, `刀山地狱`, `铁树地狱`, `蒸笼地狱`, `奈何桥` 等

**Penalty Status：** `pending`, `executing`, `completed`, `reduced`, `exempted`

#### 3.2.6 Reincarns (投胎表)

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 投胎ID |
| soul_id | INTEGER | FK → souls.id, NOT NULL | 亡魂 |
| forget_drink_status | VARCHAR(20) | DEFAULT 'pending' | 消忆状态 |
| forget_drink_by | INTEGER | FK → users.id | 消忆执行者 |
| destination | VARCHAR(50) | | 投胎方向 |
| six_realms | VARCHAR(50) | | 六道 |
| handled_by | INTEGER | FK → users.id | 办理者 |
| completed_at | DATETIME | | 完成时间 |
| notes | TEXT | | 备注 |
| created_at | DATETIME | DEFAULT NOW | 创建时间 |

**Six Realms（六道）：**
- 天人道 (Deva)
- 人道 (Human)
- 阿修罗道 (Asura)
- 畜生道 (Animal)
- 饿鬼道 (Hungry Ghost)
- 地狱道 (Hell)

**Forget Drink Status：** `pending`, `in_progress`, `completed`

#### 3.2.7 Announcements (公告表)

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 公告ID |
| title | VARCHAR(200) | NOT NULL | 标题 |
| content | TEXT | NOT NULL | 内容 |
| priority | VARCHAR(20) | DEFAULT 'normal' | 优先级 |
| target_roles | JSON | | 可见角色 |
| created_by | INTEGER | FK → users.id | 创建者 |
| created_at | DATETIME | DEFAULT NOW | 创建时间 |

---

## 4. 权限系统

### 4.1 权限矩阵

| 权限项 | 酆都大帝 | 五方鬼帝 | 十殿阎罗 | 判官 | 黑白无常 | 牛头马面 | 孟婆 | 鬼卒 | 典籍官 | 系统管理员 |
|--------|---------|---------|---------|------|---------|---------|------|------|--------|----------|
| soul.create | ✓ | ✓ | — | — | ✓ | — | — | ✓ | — | ✓ |
| soul.read | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| soul.update | ✓ | ✓ | ✓ | — | — | — | — | — | ✓ | ✓ |
| soul.delete | ✓ | ✓ | — | — | — | — | — | — | ✓ | ✓ |
| trial.create | ✓ | ✓ | ✓ | ✓ | — | — | — | — | — | ✓ |
| trial.read | ✓ | ✓ | ✓ | ✓ | — | — | — | — | ✓ | ✓ |
| trial.update | ✓ | ✓ | ✓ | ✓ | — | — | — | — | — | ✓ |
| penalty.create | ✓ | ✓ | ✓ | ✓ | — | — | — | — | — | ✓ |
| penalty.execute | ✓ | ✓ | ✓ | — | — | ✓ | — | ✓ | — | ✓ |
| penalty.read | ✓ | ✓ | ✓ | ✓ | — | ✓ | — | — | ✓ | ✓ |
| reincarn.create | ✓ | ✓ | ✓ | — | — | — | ✓ | — | — | ✓ |
| reincarn.execute | ✓ | ✓ | ✓ | — | — | — | ✓ | — | — | ✓ |
| user.create | ✓ | ✓ | — | — | — | — | — | — | — | ✓ |
| user.read | ✓ | ✓ | ✓ | ✓ | — | — | — | — | ✓ | ✓ |
| user.update | ✓ | ✓ | — | — | — | — | — | — | — | ✓ |
| user.delete | ✓ | — | — | — | — | — | — | — | — | ✓ |
| announcement.create | ✓ | ✓ | ✓ | — | — | — | — | — | — | ✓ |
| dashboard.all | ✓ | ✓ | — | — | — | — | — | — | — | ✓ |

### 4.2 区域权限

| 角色 | 可访问区域 |
|------|-----------|
| 酆都大帝 | 全部 |
| 五方鬼帝 | 各按方位（东方鬼帝→东部） |
| 十殿阎罗 | 本殿（如秦广王→第一殿） |
| 判官 | 本殿 |
| 黑白无常 | 全部 |
| 牛头马面 | 全部 |
| 孟婆 | 全部 |
| 鬼卒/夜叉 | 本地 |
| 城隍 | 本城 |
| 土地神 | 本村 |

---

## 5. API 设计

### 5.1 认证模块

| 方法 | 端点 | 说明 | 权限 |
|------|------|------|------|
| POST | /api/auth/login | 登录 | 公开 |
| POST | /api/auth/logout | 登出 | 登录用户 |
| GET | /api/auth/me | 当前用户信息 | 登录用户 |
| PUT | /api/auth/password | 修改密码 | 登录用户 |

**登录请求：**
```json
POST /api/auth/login
{
  "username": "admin",
  "password": "admin123"
}
```

**响应：**
```json
{
  "code": 200,
  "data": {
    "id": 1,
    "username": "admin",
    "full_name": "酆都大帝",
    "role": "酆都大帝",
    "permissions": ["soul.*", "trial.*", ...]
  }
}
```

### 5.2 亡魂模块

| 方法 | 端点 | 说明 | 权限 |
|------|------|------|------|
| GET | /api/souls | 亡魂列表（分页） | 登录用户 |
| GET | /api/souls/:id | 亡魂详情 | 登录用户 |
| POST | /api/souls | 创建亡魂 | soul.create |
| PUT | /api/souls/:id | 更新亡魂 | soul.update |
| DELETE | /api/souls/:id | 删除亡魂 | soul.delete |
| POST | /api/souls/:id/advance | 推进流程 | 根据步骤 |

**创建亡魂：**
```json
POST /api/souls
{
  "name": "张三",
  "death_time": "2026-05-01 15:30:00",
  "death_cause": "病故",
  "hometown": "江苏省南京市",
  "identity_number": "320102199001011234"
}
```

### 5.3 审判模块

| 方法 | 端点 | 说明 | 权限 |
|------|------|------|------|
| GET | /api/trials | 审判列表 | trial.read |
| GET | /api/trials/:id | 审判详情 | trial.read |
| POST | /api/trials | 创建审判 | trial.create |
| PUT | /api/trials/:id | 更新审判 | trial.update |
| POST | /api/trials/:id/verdict | 提交判决 | trial.update |

### 5.4 刑罚模块

| 方法 | 端点 | 说明 | 权限 |
|------|------|------|------|
| GET | /api/penalties | 刑罚列表 | penalty.read |
| GET | /api/penalties/:id | 刑罚详情 | penalty.read |
| POST | /api/penalties | 创建刑罚 | penalty.create |
| PUT | /api/penalties/:id | 更新刑罚 | penalty.update |
| POST | /api/penalties/:id/execute | 执行刑罚 | penalty.execute |
| POST | /api/penalties/:id/complete | 完成刑罚 | penalty.execute |

### 5.5 投胎模块

| 方法 | 端点 | 说明 | 权限 |
|------|------|------|------|
| GET | /api/reincarns | 投胎列表 | reincarn.read |
| GET | /api/reincarns/:id | 投胎详情 | reincarn.read |
| POST | /api/reincarns | 创建投胎记录 | reincarn.create |
| POST | /api/reincarns/:id/forget | 执行消忆 | reincarn.execute |
| POST | /api/reincarns/:id/reincarnate | 执行投胎 | reincarn.execute |

### 5.6 人员模块

| 方法 | 端点 | 说明 | 权限 |
|------|------|------|------|
| GET | /api/users | 用户列表 | user.read |
| GET | /api/users/:id | 用户详情 | user.read |
| POST | /api/users | 创建用户 | user.create |
| PUT | /api/users/:id | 更新用户 | user.update |
| DELETE | /api/users/:id | 删除用户 | user.delete |
| GET | /api/users/:id/performance | 绩效考核 | user.read |

### 5.7 工作台/看板

| 方法 | 端点 | 说明 | 权限 |
|------|------|------|------|
| GET | /api/dashboard/stats | 统计数据 | 登录用户 |
| GET | /api/dashboard/pending | 待办任务 | 登录用户 |
| GET | /api/dashboard/regions/:region | 区域统计 | 区域权限 |

---

## 6. 前端页面

### 6.1 页面结构

```
┌─────────────────────────────────────────────────────────────┐
│  [Logo] 地府管理系统          [用户名] [角色] [登出]        │
├──────────┬──────────────────────────────────────────────────┤
│          │                                                  │
│  菜单     │              主内容区域                          │
│          │                                                  │
│  工作台   │   ┌─────────────────────────────────────────┐  │
│  亡魂管理 │   │                                         │  │
│  审判管理 │   │           动态内容区                     │  │
│  刑罚执行 │   │                                         │  │
│  投胎管理 │   │                                         │  │
│  人员管理 │   └─────────────────────────────────────────┘  │
│  公告     │                                                  │
│          │                                                  │
└──────────┴──────────────────────────────────────────────────┘
```

### 6.2 页面列表

| 页面 | 路径 | 说明 | 主要操作 |
|------|------|------|---------|
| 登录页 | /login | 用户登录 | username/password 登录 |
| 工作台 | /dashboard | 仪表盘 | 统计数据、待办任务 |
| 亡魂列表 | /souls | 亡魂管理 | 列表、筛选、详情 |
| 亡魂详情 | /souls/:id | 单个亡魂 | 查看完整档案和流程 |
| 审判列表 | /trials | 审判管理 | 列表、初审、终审 |
| 刑罚列表 | /penalties | 刑罚管理 | 列表、执行、完成 |
| 投胎列表 | /reincarns | 投胎管理 | 消忆、投胎 |
| 人员列表 | /users | 人员管理 | 增删改查 |
| 公告列表 | /announcements | 公告管理 | 发布公告 |

### 6.3 响应式设计

- **桌面端 (≥1200px)**：完整侧边栏 + 宽内容区
- **平板端 (768-1199px)**：折叠侧边栏 + 窄内容区
- **移动端 (<768px)**：顶部汉堡菜单 + 全宽内容

---

## 7. 业务流程

### 7.1 亡魂标准流程（状态机）

```
[勾魂] → [登记] → [初审] → [终审] → [判刑] → [服刑] → [消忆] → [投胎]
  │         │         │         │         │         │         │         │
  │         │         │         │         │         │         │         │
  ▼         ▼         ▼         ▼         ▼         ▼         ▼         ▼
captured registered pre_trial final_trial sentenced under_penalty forget reincarnated
  │                                                         │
  └─────────────────────────────────────────────────────────┘
                         (异常流程)
```

### 7.2 各流程详细说明

#### 7.2.1 勾魂 (captured)
- **执行角色**：黑白无常
- **操作**：登记亡魂基本信息
- **下一步**：自动进入"登记"步骤

#### 7.2.2 登记 (registered)
- **执行角色**：鬼卒/夜叉
- **操作**：完善亡魂信息，分配审判殿
- **下一步**：进入"初审"

#### 7.2.3 初审 (pre_trial)
- **执行角色**：判官
- **操作**：审查亡魂生平记录，提出量刑建议
- **结果**：通过/补充材料/直接判决
- **下一步**：进入"终审"

#### 7.2.4 终审 (final_trial)
- **执行角色**：对应殿阎王
- **操作**：复核初审意见，作出最终判决
- **结果**：无罪/小罪/中罪/大罪/重罪
- **下一步**：进入"判刑"

#### 7.2.5 判刑 (sentenced)
- **执行角色**：判官
- **操作**：根据判决分配具体刑罚
- **下一步**：进入"服刑"或"消忆"（无罪直接消忆）

#### 7.2.6 服刑 (under_penalty)
- **执行角色**：牛头马面、鬼卒
- **操作**：执行地狱惩罚，记录表现
- **结果**：刑满/减刑/加刑
- **下一步**：进入"消忆"

#### 7.2.7 消忆 (forget_drink)
- **执行角色**：孟婆
- **操作**：给予忘忧茶，消除前世记忆
- **下一步**：进入"投胎"

#### 7.2.8 投胎 (reincarnated)
- **执行角色**：转轮王
- **操作**：根据生前功德分配六道
- **结果**：完成轮回，亡魂状态变为"reincarnated"

---

## 8. 测试策略

### 8.1 测试金字塔

```
           ┌───────────┐
           │    E2E    │  ← Playwright (少量关键路径)
           │   Tests   │
           ├───────────┤
           │ Integration│  ← pytest (API + DB)
           │   Tests   │
           ├───────────┤
           │  Unit     │  ← pytest (函数/类)
           │  Tests    │
           └───────────┘
```

### 8.2 单元测试 (pytest)

覆盖：models、services

```python
# tests/test_services.py
def test_soul_create():
    """测试创建亡魂"""
    pass

def test_trial_verdict():
    """测试判决逻辑"""
    pass

def test_permission_check():
    """测试权限检查"""
    pass
```

### 8.3 集成测试

覆盖：routes + database

```python
# tests/test_routes.py
def test_login_success():
    """测试成功登录"""
    pass

def test_soul_workflow():
    """测试亡魂完整流程"""
    pass
```

### 8.4 端到端测试 (Playwright)

覆盖：完整用户旅程

```python
# tests/e2e/test_soul_flow.py
async def test_full_soul_flow(page):
    """测试亡魂从勾魂到投胎的完整流程"""
    # 1. 酆都大帝登录
    await page.login("admin", "admin123")
    
    # 2. 创建判官账号
    await page.create_judge("钟馗", "judge001")
    
    # 3. 判官登录
    await page.logout()
    await page.login("judge001", "password")
    
    # 4. 登记新亡魂
    await page.register_soul("张三", "病故")
    
    # 5. 提交初审
    await page.submit_trial("张三", "小罪")
    
    # 6. 阎王登录
    await page.logout()
    await page.login("qinguang", "password")
    
    # 7. 终审判决
    await page.final_verdict("张三", "中罪")
    
    # 8. 投胎
    await page.reincarnate("张三", "人道")
```

### 8.5 测试覆盖率目标

| 层次 | 覆盖率目标 |
|------|-----------|
| Services | ≥ 80% |
| Routes | ≥ 70% |
| Overall | ≥ 60% |

---

## 9. 安全考虑

### 9.1 认证与授权

- **密码存储**：bcrypt 哈希（cost factor = 12）
- **会话管理**：Flask-Login，session 存储在服务端
- **CSRF 防护**：Flask-WTF 表单令牌
- **输入验证**：所有输入进行白名单验证

### 9.2 权限控制

- **BLP (Base Landwehr Policy)**：基于角色的访问控制
- **区域隔离**：用户只能访问其管辖范围内的数据
- **操作审计**：所有敏感操作记录审计日志

### 9.3 数据安全

- **SQL 注入**：SQLAlchemy ORM 参数化查询
- **XSS**：前端转义 + CSP 内容安全策略
- **敏感数据**：密码、角色信息加密存储

---

## 10. 部署说明

### 10.1 环境要求

- Python 3.11+
- SQLite 3.x
- 现代浏览器 (Chrome 90+, Firefox 88+, Safari 14+)

### 10.2 启动步骤

```bash
# 1. 创建虚拟环境
python -m venv venv
source venv/bin/activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 初始化数据库
python init_db.py

# 4. 运行测试
pytest

# 5. 启动服务
python run.py
# 访问 http://localhost:5000
```

### 10.3 默认账户

| 用户名 | 密码 | 角色 |
|-------|------|------|
| admin | admin123 | 酆都大帝 |
| judge001 | password | 判官 |
|无常01 | password | 黑白无常 |
| mengpo | password | 孟婆 |

---

## 11. 后续优化方向（可选）

- [ ] 添加 WebSocket 支持实时通知
- [ ] 实现完整的 RESTful API 规范 (OpenAPI/Swagger)
- [ ] 添加数据导出功能 (Excel/CSV)
- [ ] 实现邮件/消息通知
- [ ] 添加图表可视化 (ECharts)
- [ ] 支持多语言 (i18n)
- [ ] 添加 API 限流
- [ ] 实现完整的审计日志

---

## 12. 附录

### 12.1 术语表

| 术语 | 说明 |
|------|------|
| 亡魂 | 死后进入地府的魂魄 |
| 勾魂 | 黑白无常等将亡魂带入地府的动作 |
| 判官 | 辅助阎王审判亡魂的官员 |
| 六道 | 天、人、阿修罗、畜生、饿鬼、地狱 |
| 消忆 | 孟婆给予忘忧茶消除前世记忆 |
| 投胎 | 亡魂进入六道轮回 |

### 12.2 参考资料

- 《西游记》- 吴承恩
- 《聊斋志异》- 蒲松龄
- 十殿阎罗体系（民间传说）
- 佛教六道轮回说
