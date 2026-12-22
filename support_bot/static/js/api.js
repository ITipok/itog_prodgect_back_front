export const storage = {
  get token() { return localStorage.getItem("token"); },
  get sessionId() { return Number(localStorage.getItem("sessionId")); },
  set(key, value) { localStorage.setItem(key, value); },
  clear() { localStorage.clear(); },
};

async function request(path, { method = "GET", body } = {}) {
  const headers = {};
  if (storage.token) headers.Authorization = `Bearer ${storage.token}`;
  // URLSearchParams браузер отправит как форму, остальное шлём как JSON
  if (body && !(body instanceof URLSearchParams)) {
    headers["Content-Type"] = "application/json";
    body = JSON.stringify(body);
  }
  let response;
  try {
    response = await fetch(path, { method, headers, body });
  } catch {
    throw new Error("Нет связи с сервером");
  }
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    const error = new Error(typeof data.detail === "string" ? data.detail : "Проверьте введённые данные");
    error.status = response.status;
    throw error;
  }
  return data;
}

export const api = {
  register: (user) => request("/auth/register", { method: "POST", body: user }),
  login: (user) => request("/auth/login", { method: "POST", body: new URLSearchParams(user) }),
  createSession: () => request("/chat/session", { method: "POST" }),
  history: (id) => request(`/chat/history/${id}`),
  send: (session_id, text) => request("/chat/message", { method: "POST", body: { session_id, text } }),
};
