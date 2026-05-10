app.pages['souls'] = function() {
    return `
        <div class="card">
            <div style="display:flex;justify-content:space-between;margin-bottom:20px">
                <input type="text" id="soul-search" placeholder="搜索亡魂姓名" style="padding:8px;width:300px">
                <button class="btn btn-primary" onclick="app.showSoulForm()">新增亡魂</button>
            </div>
            <div id="soul-form" style="display:none;margin-bottom:20px;padding:20px;background:var(--bg-color);border-radius:5px">
                <h3>新增亡魂</h3>
                <form id="soul-form-inner" onsubmit="app.submitSoulForm(event)">
                    <div style="display:grid;grid-template-columns:1fr 1fr;gap:15px">
                        <div class="form-group">
                            <label>姓名</label>
                            <input type="text" name="name" required>
                        </div>
                        <div class="form-group">
                            <label>死亡时间</label>
                            <input type="datetime-local" name="death_time" required>
                        </div>
                        <div class="form-group">
                            <label>死因</label>
                            <input type="text" name="death_cause">
                        </div>
                        <div class="form-group">
                            <label>籍贯</label>
                            <input type="text" name="hometown">
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary" style="margin-top:15px">保存</button>
                    <button type="button" class="btn btn-secondary" onclick="app.hideSoulForm()">取消</button>
                </form>
            </div>
            <div id="soul-list"></div>
        </div>
    `;
};

app.showSoulForm = function() {
    document.getElementById('soul-form').style.display = 'block';
};

app.hideSoulForm = function() {
    document.getElementById('soul-form').style.display = 'none';
    document.getElementById('soul-form-inner').reset();
};

app.submitSoulForm = async function(e) {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = {
        name: formData.get('name'),
        death_time: formData.get('death_time').replace('T', ' ') + ':00',
        death_cause: formData.get('death_cause'),
        hometown: formData.get('hometown')
    };
    try {
        await api.souls.create(data);
        alert('创建成功');
        this.hideSoulForm();
        this.loadSouls();
    } catch (err) {
        alert(err.message);
    }
};

app.loadSouls = async function() {
    try {
        const result = await api.souls.list({});
        const list = document.getElementById('soul-list');
        if (result.data.items.length === 0) {
            list.innerHTML = '<p>暂无亡魂记录</p>';
        } else {
            list.innerHTML = '<table><thead><tr><th>ID</th><th>姓名</th><th>死亡时间</th><th>死因</th><th>当前步骤</th><th>状态</th><th>操作</th></tr></thead><tbody>' +
                result.data.items.map(s => `
                    <tr>
                        <td>${s.id}</td>
                        <td>${s.name}</td>
                        <td>${s.death_time}</td>
                        <td>${s.death_cause || '-'}</td>
                        <td>${s.current_step}</td>
                        <td>${s.status}</td>
                        <td>
                            <button class="btn btn-secondary" onclick="app.advanceSoul(${s.id})">推进流程</button>
                        </td>
                    </tr>
                `).join('') + '</tbody></table>';
        }
    } catch (e) {
        console.error('加载亡魂列表失败:', e);
    }
};

app.advanceSoul = async function(id) {
    try {
        await api.souls.advance(id);
        alert('流程已推进');
        this.loadSouls();
    } catch (e) {
        alert(e.message);
    }
};
