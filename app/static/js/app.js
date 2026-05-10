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
                    <form id="login-form">
                        <div class="form-group">
                            <label>用户名</label>
                            <input type="text" name="username" required>
                        </div>
                        <div class="form-group">
                            <label>密码</label>
                            <input type="password" name="password" required>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width:100%">登录</button>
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
            <div class="container">
                <div class="sidebar">
                    <h1>🏛️ 地府管理</h1>
                    <ul class="menu">
                        <li><a href="#" data-page="dashboard" class="active">工作台</a></li>
                        <li><a href="#" data-page="souls">亡魂管理</a></li>
                        <li><a href="#" data-page="trials">审判管理</a></li>
                        <li><a href="#" data-page="penalties">刑罚执行</a></li>
                        <li><a href="#" data-page="reincarns">投胎管理</a></li>
                        <li><a href="#" data-page="users">人员管理</a></li>
                        <li><a href="#" data-page="announcements">公告</a></li>
                    </ul>
                </div>
                <div class="main-content">
                    <div class="header">
                        <h2 id="page-title">工作台</h2>
                        <div>
                            <span>${this.currentUser.full_name} (${this.currentUser.role})</span>
                            <button class="btn btn-secondary" onclick="app.logout()">退出</button>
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
                const page = e.target.dataset.page;
                document.querySelectorAll('.menu a').forEach(a => a.classList.remove('active'));
                e.target.classList.add('active');
                this.loadPage(page);
            }
        });
    }

    async loadPage(page) {
        const titles = {
            dashboard: '工作台', souls: '亡魂管理', trials: '审判管理',
            penalties: '刑罚执行', reincarns: '投胎管理', users: '人员管理', announcements: '公告'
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
