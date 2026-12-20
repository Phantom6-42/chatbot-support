const API = '';

async function request(path, options = {}) {
  const res = await fetch(API + path, options);
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Ошибка запроса' }));
    throw new Error(err.detail || 'Ошибка запроса');
  }
  return res.json();
}

export async function register(username, password) {
  return request('/auth/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, password })
  });
}

export async function login(username, password) {
  return request('/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, password })
  });
}

export async function createSession(token) {
  return request('/chat/session', {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}` }
  });
}

export async function sendMessage(token, sessionId, text) {
  return request('/chat/message', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`
    },
    body: JSON.stringify({ session_id: sessionId, text })
  });
}

export async function getHistory(token, sessionId) {
  return request(`/chat/history/${sessionId}`, {
    headers: { Authorization: `Bearer ${token}` }
  });
}