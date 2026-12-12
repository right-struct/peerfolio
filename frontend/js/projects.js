import { api } from './api.js';

export async function getProjects(params = {}) {
  const query = new URLSearchParams(params).toString();
  const endpoint = query ? `/projects?${query}` : '/projects';
  return api.get(endpoint);
}

export async function getMyProjects() {
  return api.get('/projects/my');
}

export async function getProject(id) {
  return api.get(`/projects/${id}`);
}

export async function createProject(data) {
  return api.post('/projects', data);
}

export async function updateProject(id, data) {
  return api.patch(`/projects/${id}`, data);
}

export async function deleteProject(id) {
  return api.delete(`/projects/${id}`);
}
