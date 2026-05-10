app.pages['souls'] = function() {
    return `
        <div class="card">
            <div class="card-header">
                <span class="card-title">👻 ${i18n.t('souls')}</span>
                <button class="btn btn-primary btn-small" onclick="app.showSoulForm()">+ ${i18n.t('addNew')}</button>
            </div>
            <div class="card-body">
                <div class="search-bar">
                    <input type="text" id="soul-search" class="search-input" placeholder="${i18n.t('search')}">
                </div>
                <div id="soul-form" style="display:none; margin-bottom:20px;">
                    <div class="form-section">
                        <form id="soul-form-inner" onsubmit="app.submitSoulForm(event)">
                            <div class="form-row">
                                <div class="form-group">
                                    <label>${i18n.t('name')}</label>
                                    <input type="text" name="name" required>
                                </div>
                                <div class="form-group">
                                    <label>${i18n.t('deathTime')}</label>
                                    <input type="datetime-local" name="death_time" required>
                                </div>
                                <div class="form-group">
                                    <label>${i18n.t('deathCause')}</label>
                                    <input type="text" name="death_cause">
                                </div>
                                <div class="form-group">
                                    <label>${i18n.lang === 'zh' ? '籍贯' : 'Hometown'}</label>
                                    <input type="text" name="hometown">
                                </div>
                            </div>
                            <div class="form-actions">
                                <button type="submit" class="btn btn-primary">${i18n.t('save')}</button>
                                <button type="button" class="btn btn-secondary" onclick="app.hideSoulForm()">${i18n.t('cancel')}</button>
                            </div>
                        </form>
                    </div>
                </div>
                <div id="soul-list"></div>
            </div>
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
        alert(i18n.lang === 'zh' ? '创建成功' : 'Created successfully');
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
            list.innerHTML = `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noRecords')}</p>`;
        } else {
            list.innerHTML = `
                <div class="table-container">
                    <table>
                        <thead>
                            <tr>
                                <th>${i18n.t('id')}</th>
                                <th>${i18n.t('name')}</th>
                                <th>${i18n.t('deathTime')}</th>
                                <th>${i18n.t('deathCause')}</th>
                                <th>${i18n.t('currentStep')}</th>
                                <th>${i18n.t('status')}</th>
                                <th>${i18n.t('action')}</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${result.data.items.map(s => `
                                <tr>
                                    <td>#${s.id}</td>
                                    <td>${s.name}</td>
                                    <td>${s.death_time}</td>
                                    <td>${s.death_cause || '-'}</td>
                                    <td><span class="status-badge pending">${s.current_step}</span></td>
                                    <td><span class="status-badge ${s.status === 'under_trial' ? 'active' : s.status === 'reincarnated' ? 'completed' : 'pending'}">${s.status}</span></td>
                                    <td>
                                        <button class="btn btn-secondary btn-small" onclick="app.advanceSoul(${s.id})">${i18n.t('advance')}</button>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        }
    } catch (e) {
        console.error('加载亡魂列表失败:', e);
    }
};

app.advanceSoul = async function(id) {
    try {
        await api.souls.advance(id);
        alert(i18n.lang === 'zh' ? '流程已推进' : 'Step advanced');
        this.loadSouls();
    } catch (e) {
        alert(e.message);
    }
};
