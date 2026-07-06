import axios from "axios";

const api = axios.create({
  baseURL: "/api",
  headers: { "Content-Type": "application/json" },
});

api.interceptors.request.use((config) => {
  if (typeof window !== "undefined") {
    const token = localStorage.getItem("access_token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      if (typeof window !== "undefined") {
        localStorage.removeItem("access_token");
        localStorage.removeItem("refresh_token");
        window.location.href = "/login";
      }
    }
    return Promise.reject(error);
  }
);

export default api;

export const authAPI = {
  register: (data: { username: string; email: string; password: string }) =>
    api.post("/auth/register", data),
  login: (data: { email: string; password: string }) =>
    api.post("/auth/login", data),
  refresh: (token: string) => api.post("/auth/refresh", null, { params: { refresh_token: token } }),
  me: () => api.get("/auth/me"),
};

export const chatAPI = {
  send: (message: string, sessionId?: string) =>
    api.post("/chat/", { message, session_id: sessionId }),
  sessions: () => api.get("/chat/sessions"),
  history: (sessionId: string) => api.get(`/chat/history/${sessionId}`),
  deleteSession: (sessionId: string) => api.delete(`/chat/sessions/${sessionId}`),
  pinSession: (sessionId: string) => api.post(`/chat/sessions/${sessionId}/pin`),
};

export const adminAPI = {
  dashboard: () => api.get("/admin/dashboard"),
  users: () => api.get("/admin/users"),
  tickets: () => api.get("/admin/tickets"),
  resolveTicket: (ticketId: string) => api.post(`/admin/tickets/${ticketId}/resolve`),
  reindex: () => api.post("/admin/reindex"),
};

export const ticketAPI = {
  create: (data: { email: string; subject: string; description: string; priority: string; category: string }) =>
    api.post("/tickets/", data),
  list: () => api.get("/tickets/"),
  get: (ticketId: string) => api.get(`/tickets/${ticketId}`),
};

export const analyticsAPI = {
  dashboard: () => api.get("/analytics/dashboard"),
};

export const knowledgeAPI = {
  upload: (file: File) => {
    const formData = new FormData();
    formData.append("file", file);
    return api.post("/knowledge/upload", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });
  },
  documents: () => api.get("/knowledge/documents"),
  delete: (filename: string) => api.delete(`/knowledge/documents/${filename}`),
};
