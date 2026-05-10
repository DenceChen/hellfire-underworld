app.pages['users'] = function() {
    return `
        <div class="card">
            <div style="display:flex;justify-content:space-between;margin-bottom:20px">
                <input type="text" id="user-search" placeholder="搜索用户名" style="padding:8px;width:300px">
                <button class="btn btn-primary" onclick="app.showUserForm()">新增用户</button>
            </div>
            <div id="user-form" style="display:none;margin-bottom:20px;padding:20px;background:var(--bg-color);border-radius:5px">
                <h3>新增用户</h3>
                <form id="user-form-inner" onsubmit="app.submitUserForm(event)">
                    <div style="display:grid;grid-template-columns:1fr 1fr;gap:15px">
                        <div class="form-group">
                            <label>用户名</label>
                            <input type="text" name="username" required>
                        </div>
                        <div class="form-group">
                            <label>姓名</label>
                            <input type="text" name="full_name" required>
                        </div>
                        <div class="form-group">
                            <label>密码</label>
                            <input type="password" name="password" required>
                        </div>
                        <div class="form-group">
                            <label>角色ID</label>
                            <input type="number" name="role_id" required>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary" style="margin-top:15px">保存</button>
                    <button type="button" class="btn btn-secondary" onclick="app.hideUserForm()">取消</button>
                </form>
            </div>
            <div id="user-list"></div>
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
        alert('创建成功');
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
            list.innerHTML = '<p>暂无用户</p>';
        } else {
            list.innerHTML = '<table><thead><tr><th>ID</th><th>用户名</th><th>姓名</th><th>角色</th><th>状态</th><th>创建时间</th></tr></thead><tbody>' +
                result.data.items.map(u => `<tr><td>${u.id}</td><td>${u.username}</td><td>${u.full_name}</td><td>${u.role || '-'}</td><td>${u.status}</td><td>${u.created_at}</td></tr>`).join('') +
                '</tbody></table>';
        }
    } catch (e) {
        console.error('加载用户列表失败:', e);
    }
};
