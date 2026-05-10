app.pages['dashboard'] = function() {
    return `
        <div class="stats-grid">
            <div class="stat-card">
                <h3 id="stat-total">0</h3>
                <p>亡魂总数</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-pending">0</h3>
                <p>待处理</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-trial">0</h3>
                <p>审理中</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-reincarnated">0</h3>
                <p>已投胎</p>
            </div>
        </div>
        <div class="card">
            <h3>待办任务</h3>
            <div id="pending-list" style="margin-top:15px"></div>
        </div>
    `;
};

app.loadDashboard = async function() {
    try {
        const stats = await api.dashboard.stats();
        const data = stats.data;
        document.getElementById('stat-total').textContent = data.souls.total;
        document.getElementById('stat-pending').textContent = data.souls.pending;
        document.getElementById('stat-trial').textContent = data.souls.under_trial;
        document.getElementById('stat-reincarnated').textContent = data.souls.reincarnated;

        const pending = await api.dashboard.pending();
        const list = document.getElementById('pending-list');
        if (pending.data.length === 0) {
            list.innerHTML = '<p>暂无待办任务</p>';
        } else {
            list.innerHTML = '<table><thead><tr><th>ID</th><th>姓名</th><th>当前步骤</th><th>状态</th></tr></thead><tbody>' +
                pending.data.map(s => `<tr><td>${s.id}</td><td>${s.name}</td><td>${s.current_step}</td><td>${s.status}</td></tr>`).join('') +
                '</tbody></table>';
        }
    } catch (e) {
        console.error('加载工作台失败:', e);
    }
};
