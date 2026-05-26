// 国际化支持
const i18n = {
    lang: localStorage.getItem('lang') || 'zh',
    translations: {
        zh: {
            dashboard: '工作台', souls: '亡魂管理', trials: '审判管理', penalties: '刑罚执行',
            reincarns: '投胎管理', users: '人员管理', announcements: '系统公告', logout: '退出系统',
            totalSouls: '亡魂总数', pending: '待处理', underTrial: '审理中', reincarnated: '已投胎',
            todoTasks: '待办任务', noTasks: '暂无待办任务', id: 'ID', name: '姓名', deathTime: '死亡时间',
            deathCause: '死因', currentStep: '当前步骤', status: '状态', action: '操作',
            advance: '推进流程', addNew: '新增', search: '搜索...', username: '用户名', password: '密码',
            login: '登录', pleaseEnterUsername: '请输入用户名', pleaseEnterPassword: '请输入密码',
            noRecords: '暂无记录', save: '保存', cancel: '取消', createdAt: '创建时间', role: '角色', language: '语言'
        },
        en: {
            dashboard: 'Dashboard', souls: 'Souls', trials: 'Trials', penalties: 'Penalties',
            reincarns: 'Reincarnation', users: 'Users', announcements: 'Announcements', logout: 'Logout',
            totalSouls: 'Total Souls', pending: 'Pending', underTrial: 'Under Trial', reincarnated: 'Reincarnated',
            todoTasks: 'Todo Tasks', noTasks: 'No pending tasks', id: 'ID', name: 'Name', deathTime: 'Death Time',
            deathCause: 'Cause', currentStep: 'Current Step', status: 'Status', action: 'Action',
            advance: 'Advance', addNew: 'Add New', search: 'Search...', username: 'Username', password: 'Password',
            login: 'Login', pleaseEnterUsername: 'Enter username', pleaseEnterPassword: 'Enter password',
            noRecords: 'No records', save: 'Save', cancel: 'Cancel', createdAt: 'Created At', role: 'Role', language: 'Language'
        }
    },
    t(key) { return this.translations[this.lang][key] || key; },
    setLang(lang) {
        this.lang = lang;
        localStorage.setItem('lang', lang);
        window.dispatchEvent(new CustomEvent('langChange', { detail: { lang } }));
    }
};

class App {
    constructor() {
        this.currentUser = null;
        this.pages = {
            dashboard: () => `<div class="stats-grid"><div class="stat-card"><div class="stat-header"><div class="stat-icon">👻</div></div><div class="stat-value" id="stat-total">0</div><div class="stat-label">${i18n.t('totalSouls')}</div></div><div class="stat-card orange"><div class="stat-header"><div class="stat-icon orange">⏳</div></div><div class="stat-value" id="stat-pending">0</div><div class="stat-label">${i18n.t('pending')}</div></div><div class="stat-card purple"><div class="stat-header"><div class="stat-icon purple">⚖️</div></div><div class="stat-value" id="stat-trial">0</div><div class="stat-label">${i18n.t('underTrial')}</div></div><div class="stat-card green"><div class="stat-header"><div class="stat-icon green">🔄</div></div><div class="stat-value" id="stat-reincarnated">0</div><div class="stat-label">${i18n.t('reincarnated')}</div></div></div><div class="card"><div class="card-header"><span class="card-title">📋 ${i18n.t('todoTasks')}</span></div><div class="card-body"><div id="pending-list"></div></div></div>`,
            souls: () => `<div class="card"><div class="card-header"><span class="card-title">👻 ${i18n.t('souls')}</span><button class="btn btn-primary btn-small" onclick="app.showSoulForm()">+ ${i18n.t('addNew')}</button></div><div class="card-body"><div id="soul-form" style="display:none; margin-bottom:20px;"><form id="soul-form-inner" onsubmit="app.submitSoulForm(event)"><div class="form-row"><div class="form-group"><label>${i18n.t('name')}</label><input type="text" name="name" required></div><div class="form-group"><label>${i18n.t('deathTime')}</label><input type="datetime-local" name="death_time" required></div><div class="form-group"><label>${i18n.t('deathCause')}</label><input type="text" name="death_cause"></div><div class="form-group"><label>${i18n.lang === 'zh' ? '籍贯' : 'Hometown'}</label><input type="text" name="hometown"></div></div><div class="form-actions"><button type="submit" class="btn btn-primary">${i18n.t('save')}</button><button type="button" class="btn btn-secondary" onclick="app.hideSoulForm()">${i18n.t('cancel')}</button></div></form></div><div id="soul-list"></div></div></div>`,
            trials: () => `<div class="card"><div class="card-header"><span class="card-title">⚖️ ${i18n.t('trials')}</span></div><div class="card-body"><div class="search-bar"><input type="text" class="search-input" placeholder="${i18n.t('search')}"></div><div id="trial-list"></div></div></div>`,
            penalties: () => `<div class="card"><div class="card-header"><span class="card-title">🔥 ${i18n.t('penalties')}</span></div><div class="card-body"><div class="search-bar"><input type="text" class="search-input" placeholder="${i18n.t('search')}"></div><div id="penalty-list"></div></div></div>`,
            reincarns: () => `<div class="card"><div class="card-header"><span class="card-title">🔄 ${i18n.t('reincarns')}</span></div><div class="card-body"><div class="search-bar"><input type="text" class="search-input" placeholder="${i18n.t('search')}"></div><div id="reincarn-list"></div></div></div>`,
            users: () => `<div class="card"><div class="card-header"><span class="card-title">👥 ${i18n.t('users')}</span><button class="btn btn-primary btn-small" onclick="app.showUserForm()">+ ${i18n.t('addNew')}</button></div><div class="card-body"><div id="user-form" style="display:none; margin-bottom:20px;"><form id="user-form-inner" onsubmit="app.submitUserForm(event)"><div class="form-row"><div class="form-group"><label>${i18n.t('username')}</label><input type="text" name="username" required></div><div class="form-group"><label>${i18n.lang === 'zh' ? '姓名' : 'Full Name'}</label><input type="text" name="full_name" required></div><div class="form-group"><label>${i18n.t('password')}</label><input type="password" name="password" required></div><div class="form-group"><label>${i18n.t('role')} ID</label><input type="number" name="role_id" required></div></div><div class="form-actions"><button type="submit" class="btn btn-primary">${i18n.t('save')}</button><button type="button" class="btn btn-secondary" onclick="app.hideUserForm()">${i18n.t('cancel')}</button></div></form></div><div id="user-list"></div></div></div>`,
            audit: () => `<div class="card"><div class="card-header"><span class="card-title">📋 ${i18n.lang === 'zh' ? '审计日志' : 'Audit Logs'}</span><button class="btn btn-primary btn-small" onclick="auditManager.exportCSV()">${i18n.lang === 'zh' ? '导出CSV' : 'Export CSV'}</button></div><div class="card-body"><div class="filter-bar"><div class="filter-group"><label>${i18n.t('action')}:</label><select id="audit-filter-action" onchange="auditManager.filterByAction(this.value)"><option value="">${i18n.lang === 'zh' ? '全部' : 'All'}</option><option value="CREATE">CREATE</option><option value="UPDATE">UPDATE</option><option value="DELETE">DELETE</option><option value="LOGIN">LOGIN</option><option value="LOGOUT">LOGOUT</option></select></div><div class="filter-group"><label>${i18n.lang === 'zh' ? '开始日期' : 'Start Date'}:</label><input type="date" id="audit-filter-start" onchange="auditManager.filterByDate(this.value, document.getElementById('audit-filter-end').value)"></div><div class="filter-group"><label>${i18n.lang === 'zh' ? '结束日期' : 'End Date'}:</label><input type="date" id="audit-filter-end" onchange="auditManager.filterByDate(document.getElementById('audit-filter-start').value, this.value)"></div></div><div id="audit-list"></div></div></div>`
        };
    }

    async init() {
        await this.checkAuth();
        this.setupNavigation();
        window.addEventListener('langChange', () => this.updateUI());
    }

    async checkAuth() {
        try {
            const result = await api.auth.me();
            this.currentUser = result.data;
            this.showMainApp();
        } catch (e) { this.showLogin(); }
    }

    updateUI() {
        const currentPage = document.querySelector('.menu-link.active')?.dataset.page || 'dashboard';
        document.getElementById('page-title').textContent = this.getPageTitle(currentPage);
        document.querySelectorAll('.menu-link').forEach(link => { link.querySelector('.menu-text').textContent = this.getPageTitle(link.dataset.page); });
        document.querySelector('.user-name').textContent = this.currentUser.full_name;
        document.querySelector('.user-role').textContent = this.currentUser.role;
        document.querySelector('.logout-btn').textContent = i18n.t('logout');
        this.loadPage(currentPage);
    }

    getPageTitle(page) {
        const titles = { dashboard: i18n.t('dashboard'), souls: i18n.t('souls'), trials: i18n.t('trials'), penalties: i18n.t('penalties'), reincarns: i18n.t('reincarns'), users: i18n.t('users'), announcements: i18n.t('announcements'), audit: i18n.lang === 'zh' ? '审计日志' : 'Audit Logs' };
        return titles[page] || page;
    }

    showLogin() {
        document.getElementById('app').innerHTML = `<div class="login-container"><div class="login-box"><h2>🏛️ 地府管理系统</h2><p class="subtitle">UNDERWORLD MANAGEMENT SYSTEM</p><form id="login-form"><div class="form-group"><label>${i18n.t('username')}</label><input type="text" name="username" placeholder="${i18n.t('pleaseEnterUsername')}" required></div><div class="form-group"><label>${i18n.t('password')}</label><input type="password" name="password" placeholder="${i18n.t('pleaseEnterPassword')}" required></div><button type="submit" class="btn btn-primary" style="width:100%; margin-top:10px;">${i18n.t('login')}</button></form><div style="text-align:center; margin-top:20px;"><select id="lang-select-login" style="background:var(--bg-dark); border:1px solid var(--border-default); color:var(--text-primary); padding:8px 12px; border-radius:4px; cursor:pointer;"><option value="zh" ${i18n.lang === 'zh' ? 'selected' : ''}>中文</option><option value="en" ${i18n.lang === 'en' ? 'selected' : ''}>English</option></select></div></div></div>`;
        document.getElementById('lang-select-login').addEventListener('change', (e) => { i18n.setLang(e.target.value); this.showLogin(); });
        document.getElementById('login-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            try { await api.auth.login(formData.get('username'), formData.get('password')); window.location.reload(); }
            catch (err) { alert(err.message); }
        });
    }

    showMainApp() {
        document.getElementById('app').innerHTML = `<div class="main-layout"><div class="sidebar"><div class="logo"><h1>幽冥殿堂</h1><div class="version">v2.0.26</div></div><ul class="menu"><li class="menu-item"><a href="#" data-page="dashboard" class="menu-link active"><span class="menu-icon">📊</span><span class="menu-text">${i18n.t('dashboard')}</span></a></li><li class="menu-item"><a href="#" data-page="souls" class="menu-link"><span class="menu-icon">👻</span><span class="menu-text">${i18n.t('souls')}</span></a></li><li class="menu-item"><a href="#" data-page="trials" class="menu-link"><span class="menu-icon">⚖️</span><span class="menu-text">${i18n.t('trials')}</span></a></li><li class="menu-item"><a href="#" data-page="penalties" class="menu-link"><span class="menu-icon">🔥</span><span class="menu-text">${i18n.t('penalties')}</span></a></li><li class="menu-item"><a href="#" data-page="reincarns" class="menu-link"><span class="menu-icon">🔄</span><span class="menu-text">${i18n.t('reincarns')}</span></a></li><li class="menu-item"><a href="#" data-page="users" class="menu-link"><span class="menu-icon">👥</span><span class="menu-text">${i18n.t('users')}</span></a></li><li class="menu-item"><a href="#" data-page="announcements" class="menu-link"><span class="menu-icon">📢</span><span class="menu-text">${i18n.t('announcements')}</span></a></li>${this.currentUser && this.currentUser.permissions && this.currentUser.permissions.includes('admin') ? `<li class="menu-item"><a href="#" data-page="audit" class="menu-link"><span class="menu-icon">📋</span><span class="menu-text">${i18n.lang === 'zh' ? '审计日志' : 'Audit Logs'}</span></a></li>` : ''}</ul><div class="user-panel"><div class="user-info"><div class="user-avatar">👤</div><div class="user-details"><div class="user-name">${this.currentUser.full_name}</div><div class="user-role">${this.currentUser.role}</div></div></div></div></div><div class="main-content"><div class="header"><h2 class="page-title" id="page-title">${i18n.t('dashboard')}</h2><div class="header-actions"><select id="lang-select" style="background:var(--bg-panel); border:1px solid var(--border-default); color:var(--text-primary); padding:8px 12px; border-radius:4px; cursor:pointer; margin-right:10px;"><option value="zh" ${i18n.lang === 'zh' ? 'selected' : ''}>中文</option><option value="en" ${i18n.lang === 'en' ? 'selected' : ''}>English</option></select><button class="btn btn-secondary btn-small logout-btn" onclick="app.logout()">${i18n.t('logout')}</button></div></div><div id="page-content"></div></div></div>`;
        document.getElementById('lang-select').addEventListener('change', (e) => i18n.setLang(e.target.value));
        this.loadPage('dashboard');
    }

    setupNavigation() {
        document.addEventListener('click', (e) => {
            const link = e.target.closest('.menu-link');
            if (link && link.dataset.page) {
                e.preventDefault();
                document.querySelectorAll('.menu-link').forEach(a => a.classList.remove('active'));
                link.classList.add('active');
                this.loadPage(link.dataset.page);
            }
        });
    }

    async loadPage(page) {
        document.getElementById('page-title').textContent = this.getPageTitle(page);
        if (this.pages[page]) {
            document.getElementById('page-content').innerHTML = this.pages[page]();
        } else {
            document.getElementById('page-content').innerHTML = `<div class="card"><div class="card-body"><p style="color:var(--text-dim); text-align:center; padding:40px;">${i18n.lang === 'zh' ? '此页面正在建设中...' : 'This page is under construction...'}</p></div></div>`;
        }
        if (page === 'dashboard') this.loadDashboard();
        else if (page === 'souls') this.loadSouls();
        else if (page === 'users') this.loadUsers();
        else if (page === 'audit' && typeof auditManager !== 'undefined') auditManager.loadLogs({});
        else if (page === 'trials') this.loadTrials();
        else if (page === 'penalties') this.loadPenalties();
        else if (page === 'reincarns') this.loadReincarns();
    }

    async loadDashboard() {
        try {
            const stats = (await api.dashboard.stats()).data;
            document.getElementById('stat-total').textContent = stats.souls.total;
            document.getElementById('stat-pending').textContent = stats.souls.pending;
            document.getElementById('stat-trial').textContent = stats.souls.under_trial;
            document.getElementById('stat-reincarnated').textContent = stats.souls.reincarnated;
            const pending = (await api.dashboard.pending()).data;
            const list = document.getElementById('pending-list');
            list.innerHTML = pending.length === 0 ? `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noTasks')}</p>` : `<div class="table-container"><table><thead><tr><th>${i18n.t('id')}</th><th>${i18n.t('name')}</th><th>${i18n.t('currentStep')}</th><th>${i18n.t('status')}</th></tr></thead><tbody>${pending.map(s => `<tr><td>#${s.id}</td><td>${s.name}</td><td><span class="status-badge pending">${s.current_step}</span></td><td><span class="status-badge ${s.status === 'under_trial' ? 'active' : 'pending'}">${s.status}</span></td></tr>`).join('')}</tbody></table></div>`;
        } catch (e) { console.error('加载工作台失败:', e); }
    }

    showSoulForm() { document.getElementById('soul-form').style.display = 'block'; }
    hideSoulForm() { document.getElementById('soul-form').style.display = 'none'; document.getElementById('soul-form-inner').reset(); }

    async submitSoulForm(e) {
        e.preventDefault();
        const fd = new FormData(e.target);
        try {
            await api.souls.create({ name: fd.get('name'), death_time: fd.get('death_time').replace('T', ' ') + ':00', death_cause: fd.get('death_cause'), hometown: fd.get('hometown') });
            alert(i18n.lang === 'zh' ? '创建成功' : 'Created');
            this.hideSoulForm(); this.loadSouls();
        } catch (err) { alert(err.message); }
    }

    async loadSouls() {
        try {
            const result = (await api.souls.list({})).data;
            const list = document.getElementById('soul-list');
            list.innerHTML = result.items.length === 0 ? `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noRecords')}</p>` : `<div class="table-container"><table><thead><tr><th>${i18n.t('id')}</th><th>${i18n.t('name')}</th><th>${i18n.t('deathTime')}</th><th>${i18n.t('deathCause')}</th><th>${i18n.t('currentStep')}</th><th>${i18n.t('status')}</th><th>${i18n.t('action')}</th></tr></thead><tbody>${result.items.map(s => `<tr><td>#${s.id}</td><td>${s.name}</td><td>${s.death_time}</td><td>${s.death_cause || '-'}</td><td><span class="status-badge pending">${s.current_step}</span></td><td><span class="status-badge ${s.status === 'under_trial' ? 'active' : s.status === 'reincarnated' ? 'completed' : 'pending'}">${s.status}</span></td><td><button class="btn btn-secondary btn-small" onclick="app.advanceSoul(${s.id})">${i18n.t('advance')}</button></td></tr>`).join('')}</tbody></table></div>`;
        } catch (e) { console.error('加载亡魂列表失败:', e); }
    }

    async advanceSoul(id) { try { await api.souls.advance(id); alert(i18n.lang === 'zh' ? '流程已推进' : 'Advanced'); this.loadSouls(); } catch (e) { alert(e.message); } }

    showUserForm() { document.getElementById('user-form').style.display = 'block'; }
    hideUserForm() { document.getElementById('user-form').style.display = 'none'; document.getElementById('user-form-inner').reset(); }

    async submitUserForm(e) {
        e.preventDefault();
        const fd = new FormData(e.target);
        try {
            await api.users.create({ username: fd.get('username'), full_name: fd.get('full_name'), password: fd.get('password'), role_id: parseInt(fd.get('role_id')) });
            alert(i18n.lang === 'zh' ? '创建成功' : 'Created');
            this.hideUserForm(); this.loadUsers();
        } catch (err) { alert(err.message); }
    }

    async loadUsers() {
        try {
            const result = (await api.users.list({})).data;
            const list = document.getElementById('user-list');
            list.innerHTML = result.items.length === 0 ? `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noRecords')}</p>` : `<div class="table-container"><table><thead><tr><th>${i18n.t('id')}</th><th>${i18n.t('username')}</th><th>${i18n.lang === 'zh' ? '姓名' : 'Full Name'}</th><th>${i18n.t('role')}</th><th>${i18n.t('status')}</th><th>${i18n.t('createdAt')}</th></tr></thead><tbody>${result.items.map(u => `<tr><td>#${u.id}</td><td>${u.username}</td><td>${u.full_name}</td><td>${u.role || '-'}</td><td><span class="status-badge active">${u.status}</span></td><td>${u.created_at}</td></tr>`).join('')}</tbody></table></div>`;
        } catch (e) { console.error('加载用户列表失败:', e); }
    }

    async loadTrials() {
        try {
            const result = (await api.trials.list({})).data;
            const list = document.getElementById('trial-list');
            if (!list) return;
            list.innerHTML = result.items.length === 0 ? `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noRecords')}</p>` : `<div class="table-container"><table><thead><tr><th>${i18n.t('id')}</th><th>${i18n.lang === 'zh' ? '亡魂' : 'Soul'}</th><th>${i18n.lang === 'zh' ? '审判官' : 'Judge'}</th><th>${i18n.lang === 'zh' ? '状态' : 'Status'}</th></tr></thead><tbody>${result.items.map(t => `<tr><td>#${t.id}</td><td>${t.soul_name || '-'}</td><td>${t.judge_name || '-'}</td><td><span class="status-badge ${t.status === 'completed' ? 'completed' : 'under_trial'}">${t.status}</span></td></tr>`).join('')}</tbody></table></div>`;
        } catch (e) { console.error('加载审判列表失败:', e); }
    }

    async loadPenalties() {
        try {
            const result = (await api.penalties.list({})).data;
            const list = document.getElementById('penalty-list');
            if (!list) return;
            list.innerHTML = result.items.length === 0 ? `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noRecords')}</p>` : `<div class="table-container"><table><thead><tr><th>${i18n.t('id')}</th><th>${i18n.lang === 'zh' ? '亡魂' : 'Soul'}</th><th>${i18n.lang === 'zh' ? '刑罚类型' : 'Type'}</th><th>${i18n.lang === 'zh' ? '状态' : 'Status'}</th></tr></thead><tbody>${result.items.map(p => `<tr><td>#${p.id}</td><td>${p.soul_name || '-'}</td><td>${p.penalty_type || '-'}</td><td><span class="status-badge ${p.status === 'completed' ? 'completed' : 'under_penalty'}">${p.status}</span></td></tr>`).join('')}</tbody></table></div>`;
        } catch (e) { console.error('加载刑罚列表失败:', e); }
    }

    async loadReincarns() {
        try {
            const result = (await api.reincarns.list({})).data;
            const list = document.getElementById('reincarn-list');
            if (!list) return;
            list.innerHTML = result.items.length === 0 ? `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noRecords')}</p>` : `<div class="table-container"><table><thead><tr><th>${i18n.t('id')}</th><th>${i18n.lang === 'zh' ? '亡魂' : 'Soul'}</th><th>${i18n.lang === 'zh' ? '来世' : 'Next Life'}</th><th>${i18n.lang === 'zh' ? '状态' : 'Status'}</th></tr></thead><tbody>${result.items.map(r => `<tr><td>#${r.id}</td><td>${r.soul_name || '-'}</td><td>${r.destination || '-'}</td><td><span class="status-badge ${r.status === 'reincarnated' ? 'completed' : 'awaiting_reincarnation'}">${r.status}</span></td></tr>`).join('')}</tbody></table></div>`;
        } catch (e) { console.error('加载投胎列表失败:', e); }
    }

    async logout() { await api.auth.logout(); window.location.reload(); }
}

const app = new App();
document.addEventListener('DOMContentLoaded', () => app.init());
