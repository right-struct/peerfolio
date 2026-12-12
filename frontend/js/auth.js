import { api, setToken, getToken, isLoggedIn } from './api.js';

export async function register(name, email, password) {
  const data = await api.post('/auth/register', { name, email, password });
  return data;
}

export async function login(email, password) {
  const data = await api.post('/auth/login', { email, password });
  setToken(data.access_token);
  return data;
}

export async function logout() {
  setToken(null);
  window.location.href = '/login.html';
}

export async function getCurrentUser() {
  if (!isLoggedIn()) return null;
  try {
    return await api.get('/auth/me');
  } catch {
    return null;
  }
}

export { isLoggedIn, getToken };
