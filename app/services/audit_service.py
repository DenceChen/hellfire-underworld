import json
from app.models.audit import AuditLog


class AuditService:
    """审计日志服务"""

    @staticmethod
    def record_action(action, actor_id, object_type, object_id,
                     old_value=None, new_value=None, ip_address=None):
        """记录审计日志

        Args:
            action: 操作类型 (created/updated/deleted/status_changed)
            actor_id: 操作者ID
            object_type: 对象类型 (soul/trial/penalty/reincarn/user/role)
            object_id: 对象ID
            old_value: 旧值 (dict)
            new_value: 新值 (dict)
            ip_address: IP地址
        """
        log = AuditLog(
            action=action,
            actor_id=actor_id,
            object_type=object_type,
            object_id=object_id,
            old_value=json.dumps(old_value) if old_value is not None else None,
            new_value=json.dumps(new_value) if new_value is not None else None,
            ip_address=ip_address
        )
        from app.extensions import db
        db.session.add(log)
        db.session.commit()
        return log

    @staticmethod
    def query_logs(filters=None, page=1, per_page=20):
        """查询日志，支持过滤

        Args:
            filters: 过滤条件 dict
            page: 页码
            per_page: 每页数量

        Returns:
            分页结果 dict
        """
        query = AuditLog.query

        if filters:
            if filters.get('action'):
                query = query.filter(AuditLog.action == filters['action'])
            if filters.get('object_type'):
                query = query.filter(AuditLog.object_type == filters['object_type'])
            if filters.get('object_id'):
                query = query.filter(AuditLog.object_id == filters['object_id'])
            if filters.get('actor_id'):
                query = query.filter(AuditLog.actor_id == filters['actor_id'])
            if filters.get('start_date'):
                query = query.filter(AuditLog.timestamp >= filters['start_date'])
            if filters.get('end_date'):
                query = query.filter(AuditLog.timestamp <= filters['end_date'])

        pagination = query.order_by(AuditLog.timestamp.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def get_log(log_id):
        """获取单条日志"""
        return AuditLog.query.get(log_id)

    @staticmethod
    def get_stats(start_date=None, end_date=None):
        """获取统计数据

        Args:
            start_date: 开始日期
            end_date: 结束日期

        Returns:
            统计dict
        """
        query = AuditLog.query

        if start_date:
            query = query.filter(AuditLog.timestamp >= start_date)
        if end_date:
            query = query.filter(AuditLog.timestamp <= end_date)

        total = query.count()

        # 按操作类型统计
        action_stats = {}
        for action in ['created', 'updated', 'deleted', 'status_changed']:
            action_stats[action] = query.filter(AuditLog.action == action).count()

        # 按对象类型统计
        type_stats = {}
        for obj_type in ['soul', 'trial', 'penalty', 'reincarn', 'user', 'role']:
            type_stats[obj_type] = query.filter(AuditLog.object_type == obj_type).count()

        return {
            'total': total,
            'by_action': action_stats,
            'by_object_type': type_stats
        }