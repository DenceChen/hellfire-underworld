// 审计日志管理
class AuditManager {
    constructor() {
        this.logs = [];
        this.currentFilters = {};
    }

    async loadLogs(filters = {}) {
        this.currentFilters = filters;
        try {
            const params = new URLSearchParams(filters);
            const result = await api.audit.list(Object.fromEntries(params));
            this.logs = result.data.items || [];
            this.render();
        } catch (e) {
            console.error('加载审计日志失败:', e);
        }
    }

    filterByAction(action) {
        if (action) {
            this.loadLogs({ ...this.currentFilters, action });
        } else {
            this.loadLogs({});
        }
    }

    filterByDate(startDate, endDate) {
        if (startDate) this.currentFilters.start_date = startDate;
        if (endDate) this.currentFilters.end_date = endDate;
        else delete this.currentFilters.start_date;
        delete this.currentFilters.end_date;
        this.loadLogs(this.currentFilters);
    }

    filterByActor(actorId) {
        if (actorId) {
            this.loadLogs({ ...this.currentFilters, actor_id: actorId });
        } else {
            this.loadLogs({});
        }
    }

    async showDetail(logId) {
        try {
            const result = await api.audit.get(logId);
            const log = result.data;
            this.renderDetailModal(log);
        } catch (e) {
            console.error('加载日志详情失败:', e);
        }
    }

    render() {
        const container = document.getElementById('audit-list');
        if (!container) return;

        if (this.logs.length === 0) {
            container.innerHTML = `<p style="color:var(--text-dim); text-align:center; padding:30px;">${i18n.t('noRecords')}</p>`;
            return;
        }

        container.innerHTML = `
            <div class="table-container">
                <table>
                    <thead>
                        <tr>
                            <th>${i18n.t('id')}</th>
                            <th>${i18n.lang === 'zh' ? '时间' : 'Time'}</th>
                            <th>${i18n.lang === 'zh' ? '用户' : 'User'}</th>
                            <th>${i18n.t('action')}</th>
                            <th>${i18n.lang === 'zh' ? '对象' : 'Object'}</th>
                            <th>${i18n.lang === 'zh' ? '操作详情' : 'Details'}</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${this.logs.map(log => `
                            <tr>
                                <td>#${log.id}</td>
                                <td>${log.timestamp}</td>
                                <td>${log.actor_name || log.actor_id}</td>
                                <td><span class="status-badge ${this.getActionBadgeClass(log.action)}">${log.action}</span></td>
                                <td>${log.object_type}: ${log.object_id || '-'}</td>
                                <td>
                                    <button class="btn btn-small btn-secondary" onclick="auditManager.showDetail(${log.id})">
                                        ${i18n.lang === 'zh' ? '查看' : 'View'}
                                    </button>
                                </td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            </div>
        `;
    }

    getActionBadgeClass(action) {
        const classMap = {
            'CREATE': 'active',
            'UPDATE': 'under_trial',
            'DELETE': 'trapped',
            'LOGIN': 'pending',
            'LOGOUT': 'pending'
        };
        return classMap[action] || 'pending';
    }

    renderDetailModal(log) {
        const modal = document.getElementById('audit-detail-modal') || this.createModalElement();
        document.getElementById('audit-detail-content').innerHTML = `
            <div class="detail-section">
                <div class="detail-row">
                    <span class="detail-label">ID:</span>
                    <span class="detail-value">#${log.id}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">${i18n.lang === 'zh' ? '时间' : 'Time'}:</span>
                    <span class="detail-value">${log.timestamp}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">${i18n.lang === 'zh' ? '用户' : 'User'}:</span>
                    <span class="detail-value">${log.actor_name || log.actor_id}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">${i18n.t('action')}:</span>
                    <span class="detail-value">${log.action}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">${i18n.lang === 'zh' ? '对象类型' : 'Object Type'}:</span>
                    <span class="detail-value">${log.object_type}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">ID:</span>
                    <span class="detail-value">${log.object_id || '-'}</span>
                </div>
            </div>
            ${log.old_value || log.new_value ? `
            <div class="detail-changes">
                ${log.old_value ? `
                <div class="change-block">
                    <div class="change-label">${i18n.lang === 'zh' ? '修改前' : 'Old Value'}:</div>
                    <pre class="change-content">${this.formatJSON(log.old_value)}</pre>
                </div>
                ` : ''}
                ${log.new_value ? `
                <div class="change-block">
                    <div class="change-label">${i18n.lang === 'zh' ? '修改后' : 'New Value'}:</div>
                    <pre class="change-content">${this.formatJSON(log.new_value)}</pre>
                </div>
                ` : ''}
            </div>
            ` : ''}
        `;
        modal.style.display = 'block';
    }

    createModalElement() {
        const modal = document.createElement('div');
        modal.id = 'audit-detail-modal';
        modal.className = 'modal';
        modal.innerHTML = `
            <div class="modal-content">
                <div class="modal-header">
                    <span class="modal-title">${i18n.lang === 'zh' ? '审计日志详情' : 'Audit Log Detail'}</span>
                    <span class="modal-close" onclick="auditManager.closeModal()">&times;</span>
                </div>
                <div class="modal-body" id="audit-detail-content"></div>
            </div>
        `;
        document.body.appendChild(modal);
        return modal;
    }

    closeModal() {
        const modal = document.getElementById('audit-detail-modal');
        if (modal) modal.style.display = 'none';
    }

    formatJSON(obj) {
        if (typeof obj === 'string') {
            try {
                obj = JSON.parse(obj);
            } catch (e) {
                return obj;
            }
        }
        return JSON.stringify(obj, null, 2);
    }

    exportCSV() {
        const headers = ['ID', i18n.lang === 'zh' ? '时间' : 'Time', i18n.lang === 'zh' ? '用户' : 'User', i18n.lang === 'zh' ? '操作' : 'Action', i18n.lang === 'zh' ? '对象类型' : 'Object Type', i18n.lang === 'zh' ? '对象ID' : 'Object ID'];
        const rows = this.logs.map(log => [
            log.id,
            log.timestamp,
            log.actor_name || log.actor_id,
            log.action,
            log.object_type,
            log.object_id || ''
        ]);

        const csvContent = [headers, ...rows]
            .map(row => row.map(cell => `"${cell}"`).join(','))
            .join('\n');

        const blob = new Blob(['﻿' + csvContent], { type: 'text/csv;charset=utf-8;' });
        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `audit_logs_${new Date().toISOString().split('T')[0]}.csv`;
        link.click();
        URL.revokeObjectURL(url);
    }
}

const auditManager = new AuditManager();