app.pages['dashboard'] = function() {
    return `
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon">👻</div>
                </div>
                <div class="stat-value" id="stat-total">0</div>
                <div class="stat-label">${i18n.t('totalSouls')}</div>
            </div>
            <div class="stat-card orange">
                <div class="stat-header">
                    <div class="stat-icon orange">⏳</div>
                </div>
                <div class="stat-value" id="stat-pending">0</div>
                <div class="stat-label">${i18n.t('pending')}</div>
            </div>
            <div class="stat-card purple">
                <div class="stat-header">
                    <div class="stat-icon purple">⚖️</div>
                </div>
                <div class="stat-value" id="stat-trial">0</div>
                <div class="stat-label">${i18n.t('underTrial')}</div>
            </div>
            <div class="stat-card green">
                <div class="stat-header">
                    <div class="stat-icon green">🔄</div>
                </div>
                <div class="stat-value" id="stat-reincarnated">0</div>
                <div class="stat-label">${i18n.t('reincarnated')}</div>
            </div>
        </div>
        <div class="card">
            <div class="card-header">
                <span class="card-title">📋 ${i18n.t('todoTasks')}</span>
            </div>
            <div class="card-body">
                <div id="pending-list"></div>
            </div>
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
            list.innerHTML = `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noTasks')}</p>`;
        } else {
            list.innerHTML = `
                <div class="table-container">
                    <table>
                        <thead>
                            <tr>
                                <th>${i18n.t('id')}</th>
                                <th>${i18n.t('name')}</th>
                                <th>${i18n.t('currentStep')}</th>
                                <th>${i18n.t('status')}</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${pending.data.map(s => `
                                <tr>
                                    <td>#${s.id}</td>
                                    <td>${s.name}</td>
                                    <td><span class="status-badge pending">${s.current_step}</span></td>
                                    <td><span class="status-badge ${s.status === 'under_trial' ? 'active' : 'pending'}">${s.status}</span></td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        }
    } catch (e) {
        console.error('加载工作台失败:', e);
    }
};
