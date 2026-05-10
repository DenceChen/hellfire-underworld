app.pages['users'] = function() {
    return `
        <div class="card">
            <div class="card-header">
                <span class="card-title">👥 ${i18n.t('users')}</span>
                <button class="btn btn-primary btn-small" onclick="app.showUserForm()">+ ${i18n.t('addNew')}</button>
            </div>
            <div class="card-body">
                <div class="search-bar">
                    <input type="text" id="user-search" class="search-input" placeholder="${i18n.t('search')}">
                </div>
                <div id="user-form" style="display:none; margin-bottom:20px;">
                    <div class="form-section">
                        <form id="user-form-inner" onsubmit="app.submitUserForm(event)">
                            <div class="form-row">
                                <div class="form-group">
                                    <label>${i18n.t('username')}</label>
                                    <input type="text" name="username" required>
                                </div>
                                <div class="form-group">
                                    <label>${i18n.lang === 'zh' ? '姓名' : 'Full Name'}</label>
                                    <input type="text" name="full_name" required>
                                </div>
                                <div class="form-group">
                                    <label>${i18n.t('password')}</label>
                                    <input type="password" name="password" required>
                                </div>
                                <div class="form-group">
                                    <label>${i18n.t('role')} ID</label>
                                    <input type="number" name="role_id" required>
                                </div>
                            </div>
                            <div class="form-actions">
                                <button type="submit" class="btn btn-primary">${i18n.t('save')}</button>
                                <button type="button" class="btn btn-secondary" onclick="app.hideUserForm()">${i18n.t('cancel')}</button>
                            </div>
                        </form>
                    </div>
                </div>
                <div id="user-list"></div>
            </div>
        </div>
    `;
};

app.showUserForm = function() {
    document.getElementById('user-form').style.display = 'block';
};

app.hideUserForm = function() {
    document.getElementById('user-form').style.display = 'none';
    document.getElementById('user-form-inner').reset();
};

app.submitUserForm = async function(e) {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = {
        username: formData.get('username'),
        full_name: formData.get('full_name'),
        password: formData.get('password'),
        role_id: parseInt(formData.get('role_id'))
    };
    try {
        await api.users.create(data);
        alert(i18n.lang === 'zh' ? '创建成功' : 'Created successfully');
        this.hideUserForm();
        this.loadUsers();
    } catch (err) {
        alert(err.message);
    }
};

app.loadUsers = async function() {
    try {
        const result = await api.users.list({});
        const list = document.getElementById('user-list');
        if (result.data.items.length === 0) {
            list.innerHTML = `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noRecords')}</p>`;
        } else {
            list.innerHTML = `
                <div class="table-container">
                    <table>
                        <thead>
                            <tr>
                                <th>${i18n.t('id')}</th>
                                <th>${i18n.t('username')}</th>
                                <th>${i18n.lang === 'zh' ? '姓名' : 'Full Name'}</th>
                                <th>${i18n.t('role')}</th>
                                <th>${i18n.t('status')}</th>
                                <th>${i18n.t('createdAt')}</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${result.data.items.map(u => `
                                <tr>
                                    <td>#${u.id}</td>
                                    <td>${u.username}</td>
                                    <td>${u.full_name}</td>
                                    <td>${u.role || '-'}</td>
                                    <td><span class="status-badge active">${u.status}</span></td>
                                    <td>${u.created_at}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        }
    } catch (e) {
        console.error('加载用户列表失败:', e);
    }
};
