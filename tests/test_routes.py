import pytest

def test_login_success(client):
    """测试成功登录"""
    response = client.post('/api/auth/login', json={
        'username': 'admin',
        'password': 'password123'
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data['code'] == 200
    assert data['data']['username'] == 'admin'

def test_login_failure(client):
    """测试登录失败"""
    response = client.post('/api/auth/login', json={
        'username': 'admin',
        'password': 'wrong'
    })
    assert response.status_code == 401

def test_get_current_user(client):
    """测试获取当前用户"""
    # 先登录
    client.post('/api/auth/login', json={
        'username': 'admin',
        'password': 'password123'
    })
    # 获取当前用户
    response = client.get('/api/auth/me')
    assert response.status_code == 200
    data = response.get_json()
    assert data['code'] == 200