// 国际化支持
const i18n = {
    lang: localStorage.getItem('lang') || 'zh',
    translations: {
        zh: {
            dashboard: '工作台',
            souls: '亡魂管理',
            trials: '审判管理',
            penalties: '刑罚执行',
            reincarns: '投胎管理',
            users: '人员管理',
            announcements: '系统公告',
            logout: '退出系统',
            totalSouls: '亡魂总数',
            pending: '待处理',
            underTrial: '审理中',
            reincarnated: '已投胎',
            todoTasks: '待办任务',
            noTasks: '暂无待办任务',
            id: 'ID',
            name: '姓名',
            deathTime: '死亡时间',
            deathCause: '死因',
            currentStep: '当前步骤',
            status: '状态',
            action: '操作',
            advance: '推进流程',
            addNew: '新增',
            search: '搜索...',
            username: '用户名',
            password: '密码',
            login: '登录',
            pleaseEnterUsername: '请输入用户名',
            pleaseEnterPassword: '请输入密码',
            noRecords: '暂无记录',
            save: '保存',
            cancel: '取消',
            createdAt: '创建时间',
            role: '角色',
            language: '语言'
        },
        en: {
            dashboard: 'Dashboard',
            souls: 'Souls',
            trials: 'Trials',
            penalties: 'Penalties',
            reincarns: 'Reincarnation',
            users: 'Users',
            announcements: 'Announcements',
            logout: 'Logout',
            totalSouls: 'Total Souls',
            pending: 'Pending',
            underTrial: 'Under Trial',
            reincarnated: 'Reincarnated',
            todoTasks: 'Todo Tasks',
            noTasks: 'No pending tasks',
            id: 'ID',
            name: 'Name',
            deathTime: 'Death Time',
            deathCause: 'Cause',
            currentStep: 'Current Step',
            status: 'Status',
            action: 'Action',
            advance: 'Advance',
            addNew: 'Add New',
            search: 'Search...',
            username: 'Username',
            password: 'Password',
            login: 'Login',
            pleaseEnterUsername: 'Enter username',
            pleaseEnterPassword: 'Enter password',
            noRecords: 'No records',
            save: 'Save',
            cancel: 'Cancel',
            createdAt: 'Created At',
            role: 'Role',
            language: 'Language'
        }
    },
    t(key) {
        return this.translations[this.lang][key] || key;
    },
    setLang(lang) {
        this.lang = lang;
        localStorage.setItem('lang', lang);
        // 触发自定义事件通知 App 更新 UI
        window.dispatchEvent(new CustomEvent('langChange', { detail: { lang } }));
    }
};

class App {
    constructor() {
        this.currentUser = null;
        this.pages = {};
    }

    async init() {
        await this.checkAuth();
        this.setupNavigation();
        // 监听语言切换事件
        window.addEventListener('langChange', (e) => {
            this.updateUI();
        });
    }

    async checkAuth() {
        try {
            const result = await api.auth.me();
            this.currentUser = result.data;
            this.showMainApp();
        } catch (e) {
            this.showLogin();
        }
    }

    updateUI() {
        // 更新页面标题
        const currentPage = document.querySelector('.menu-link.active')?.dataset.page || 'dashboard';
        document.getElementById('page-title').textContent = this.getPageTitle(currentPage);

        // 更新菜单
        document.querySelectorAll('.menu-link').forEach(link => {
            const page = link.dataset.page;
            link.querySelector('.menu-text').textContent = this.getPageTitle(page);
        });

        // 更新用户信息
        document.querySelector('.user-name').textContent = this.currentUser.full_name;
        document.querySelector('.user-role').textContent = this.currentUser.role;

        // 更新按钮
        document.querySelector('.logout-btn').textContent = i18n.t('logout');

        // 更新当前页面内容
        this.loadPage(currentPage);
    }

    getPageTitle(page) {
        const titles = {
            dashboard: i18n.t('dashboard'),
            souls: i18n.t('souls'),
            trials: i18n.t('trials'),
            penalties: i18n.t('penalties'),
            reincarns: i18n.t('reincarns'),
            users: i18n.t('users'),
            announcements: i18n.t('announcements')
        };
        return titles[page] || page;
    }

    showLogin() {
        document.getElementById('app').innerHTML = `
            <div class="login-container">
                <div class="login-box">
                    <h2>🏛️ 地府管理系统</h2>
                    <p class="subtitle">UNDERWORLD MANAGEMENT SYSTEM</p>
                    <form id="login-form">
                        <div class="form-group">
                            <label>${i18n.t('username')}</label>
                            <input type="text" name="username" placeholder="${i18n.t('pleaseEnterUsername')}" required>
                        </div>
                        <div class="form-group">
                            <label>${i18n.t('password')}</label>
                            <input type="password" name="password" placeholder="${i18n.t('pleaseEnterPassword')}" required>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width:100%; margin-top:10px;">${i18n.t('login')}</button>
                    </form>
                    <div style="text-align:center; margin-top:20px;">
                        <select id="lang-select-login" style="background:var(--bg-dark); border:1px solid var(--border-default); color:var(--text-primary); padding:8px 12px; border-radius:4px; cursor:pointer;">
                            <option value="zh" ${i18n.lang === 'zh' ? 'selected' : ''}>中文</option>
                            <option value="en" ${i18n.lang === 'en' ? 'selected' : ''}>English</option>
                        </select>
                    </div>
                </div>
            </div>
        `;

        document.getElementById('lang-select-login').addEventListener('change', (e) => {
            i18n.setLang(e.target.value);
            this.showLogin();
        });

        document.getElementById('login-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            try {
                await api.auth.login(formData.get('username'), formData.get('password'));
                window.location.reload();
            } catch (err) {
                alert(err.message);
            }
        });
    }

    showMainApp() {
        document.getElementById('app').innerHTML = `
            <div class="main-layout">
                <div class="sidebar">
                    <div class="logo">
                        <h1>🏛️ UNDERWORLD</h1>
                        <div class="version">v2.0.26</div>
                    </div>
                    <ul class="menu">
                        <li class="menu-item">
                            <a href="#" data-page="dashboard" class="menu-link active">
                                <span class="menu-icon">📊</span>
                                <span class="menu-text">${i18n.t('dashboard')}</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="souls" class="menu-link">
                                <span class="menu-icon">👻</span>
                                <span class="menu-text">${i18n.t('souls')}</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="trials" class="menu-link">
                                <span class="menu-icon">⚖️</span>
                                <span class="menu-text">${i18n.t('trials')}</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="penalties" class="menu-link">
                                <span class="menu-icon">🔥</span>
                                <span class="menu-text">${i18n.t('penalties')}</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="reincarns" class="menu-link">
                                <span class="menu-icon">🔄</span>
                                <span class="menu-text">${i18n.t('reincarns')}</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="users" class="menu-link">
                                <span class="menu-icon">👥</span>
                                <span class="menu-text">${i18n.t('users')}</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="announcements" class="menu-link">
                                <span class="menu-icon">📢</span>
                                <span class="menu-text">${i18n.t('announcements')}</span>
                            </a>
                        </li>
                    </ul>
                    <div class="user-panel">
                        <div class="user-info">
                            <div class="user-avatar">👤</div>
                            <div class="user-details">
                                <div class="user-name">${this.currentUser.full_name}</div>
                                <div class="user-role">${this.currentUser.role}</div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="main-content">
                    <div class="header">
                        <h2 class="page-title" id="page-title">${i18n.t('dashboard')}</h2>
                        <div class="header-actions">
                            <select id="lang-select" style="background:var(--bg-panel); border:1px solid var(--border-default); color:var(--text-primary); padding:8px 12px; border-radius:4px; cursor:pointer; margin-right:10px;">
                                <option value="zh" ${i18n.lang === 'zh' ? 'selected' : ''}>中文</option>
                                <option value="en" ${i18n.lang === 'en' ? 'selected' : ''}>English</option>
                            </select>
                            <button class="btn btn-secondary btn-small logout-btn" onclick="app.logout()">${i18n.t('logout')}</button>
                        </div>
                    </div>
                    <div id="page-content"></div>
                </div>
            </div>
        `;

        document.getElementById('lang-select').addEventListener('change', (e) => {
            i18n.setLang(e.target.value);
        });

        this.loadPage('dashboard');
    }

    setupNavigation() {
        document.addEventListener('click', (e) => {
            if (e.target.matches('[data-page]')) {
                e.preventDefault();
                const link = e.target.closest('.menu-link');
                const page = link.dataset.page;
                document.querySelectorAll('.menu-link').forEach(a => a.classList.remove('active'));
                link.classList.add('active');
                this.loadPage(page);
            }
        });
    }

    async loadPage(page) {
        document.getElementById('page-title').textContent = this.getPageTitle(page);
        document.getElementById('page-content').innerHTML = this.pages[page]();

        if (page === 'dashboard') {
            this.loadDashboard();
        } else if (page === 'souls') {
            this.loadSouls();
        } else if (page === 'users') {
            this.loadUsers();
        }
    }

    async logout() {
        await api.auth.logout();
        window.location.reload();
    }
}

const app = new App();
document.addEventListener('DOMContentLoaded', () => app.init());
