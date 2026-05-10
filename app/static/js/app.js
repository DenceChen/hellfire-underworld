class App {
    constructor() {
        this.currentUser = null;
        this.pages = {};
    }

    async init() {
        await this.checkAuth();
        this.setupNavigation();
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

    showLogin() {
        document.getElementById('app').innerHTML = `
            <div class="login-container">
                <div class="login-box">
                    <h2>地府管理系统</h2>
                    <p class="subtitle">UNDERWORLD MANAGEMENT SYSTEM</p>
                    <form id="login-form">
                        <div class="form-group">
                            <label>用户名</label>
                            <input type="text" name="username" placeholder="请输入用户名" required>
                        </div>
                        <div class="form-group">
                            <label>密码</label>
                            <input type="password" name="password" placeholder="请输入密码" required>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width:100%; margin-top:10px;">登 录</button>
                    </form>
                </div>
            </div>
        `;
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
                                <span class="menu-text">工作台</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="souls" class="menu-link">
                                <span class="menu-icon">👻</span>
                                <span class="menu-text">亡魂管理</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="trials" class="menu-link">
                                <span class="menu-icon">⚖️</span>
                                <span class="menu-text">审判管理</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="penalties" class="menu-link">
                                <span class="menu-icon">🔥</span>
                                <span class="menu-text">刑罚执行</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="reincarns" class="menu-link">
                                <span class="menu-icon">🔄</span>
                                <span class="menu-text">投胎管理</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="users" class="menu-link">
                                <span class="menu-icon">👥</span>
                                <span class="menu-text">人员管理</span>
                            </a>
                        </li>
                        <li class="menu-item">
                            <a href="#" data-page="announcements" class="menu-link">
                                <span class="menu-icon">📢</span>
                                <span class="menu-text">系统公告</span>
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
                        <h2 class="page-title" id="page-title">工作台</h2>
                        <div class="header-actions">
                            <button class="btn btn-secondary btn-small" onclick="app.logout()">退出系统</button>
                        </div>
                    </div>
                    <div id="page-content"></div>
                </div>
            </div>
        `;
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
        const titles = {
            dashboard: '工作台', souls: '亡魂管理', trials: '审判管理',
            penalties: '刑罚执行', reincarns: '投胎管理', users: '人员管理', announcements: '系统公告'
        };
        document.getElementById('page-title').textContent = titles[page] || page;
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
