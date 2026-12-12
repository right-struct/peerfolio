import { api } from './api.js';

export async function getFeedback(projectId) {
  return api.get(`/projects/${projectId}/feedback`);
}

export async function addFeedback(projectId, content) {
  return api.post(`/projects/${projectId}/feedback`, { content });
}

export async function updateFeedback(id, content) {
  return api.patch(`/feedback/${id}`, { content });
}

export async function deleteFeedback(id) {
  return api.delete(`/feedback/${id}`);
}

export async function markAddressed(id) {
  return api.patch(`/feedback/${id}/addressed`);
}
