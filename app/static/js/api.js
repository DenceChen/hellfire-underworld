const API_BASE = '/api';

const api = {
    async request(method, endpoint, data = null) {
        const options = {
            method,
            headers: { 'Content-Type': 'application/json' },
            credentials: 'include'
        };
        if (data) {
            options.body = JSON.stringify(data);
        }
        const response = await fetch(`${API_BASE}${endpoint}`, options);
        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.message || '请求失败');
        }
        return result;
    },

    auth: {
        login: (username, password) => api.request('POST', '/auth/login', { username, password }),
        logout: () => api.request('POST', '/auth/logout'),
        me: () => api.request('GET', '/auth/me')
    },

    souls: {
        list: (params) => api.request('GET', `/souls?${new URLSearchParams(params)}`),
        get: (id) => api.request('GET', `/souls/${id}`),
        create: (data) => api.request('POST', '/souls', data),
        update: (id, data) => api.request('PUT', `/souls/${id}`, data),
        delete: (id) => api.request('DELETE', `/souls/${id}`),
        advance: (id) => api.request('POST', `/souls/${id}/advance`)
    },

    trials: {
        list: (params) => api.request('GET', `/trials?${new URLSearchParams(params)}`),
        create: (data) => api.request('POST', '/trials', data),
        verdict: (id, data) => api.request('POST', `/trials/${id}/verdict`, data)
    },

    penalties: {
        list: (params) => api.request('GET', `/penalties?${new URLSearchParams(params)}`),
        create: (data) => api.request('POST', '/penalties', data),
        execute: (id) => api.request('POST', `/penalties/${id}/execute`),
        complete: (id, notes) => api.request('POST', `/penalties/${id}/complete`, { notes })
    },

    reincarns: {
        list: (params) => api.request('GET', `/reincarns?${new URLSearchParams(params)}`),
        create: (data) => api.request('POST', '/reincarns', data),
        forget: (id) => api.request('POST', `/reincarns/${id}/forget`),
        reincarnate: (id, data) => api.request('POST', `/reincarns/${id}/reincarnate`, data)
    },

    users: {
        list: (params) => api.request('GET', `/users?${new URLSearchParams(params)}`),
        get: (id) => api.request('GET', `/users/${id}`),
        create: (data) => api.request('POST', '/users', data),
        update: (id, data) => api.request('PUT', `/users/${id}`, data),
        delete: (id) => api.request('DELETE', `/users/${id}`)
    },

    dashboard: {
        stats: () => api.request('GET', '/dashboard/stats'),
        pending: () => api.request('GET', '/dashboard/pending')
    },

    audit: {
        list: (params) => api.request('GET', `/audit/logs?${new URLSearchParams(params)}`),
        get: (id) => api.request('GET', `/audit/logs/${id}`)
    }
};
