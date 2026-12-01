export type Message = {
  id: string;
  username: string;
  text: string;
  created_at: string;
};

export type AppInfo = {
  name: string;
  version: string;
  environment: string;
};

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
    ...init,
  });

  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || `Request failed (${response.status})`);
  }

  return response.json() as Promise<T>;
}

export function fetchInfo(): Promise<AppInfo> {
  return request<AppInfo>("/api/info");
}

export function fetchMessages(): Promise<{ messages: Message[] }> {
  return request<{ messages: Message[] }>("/api/messages");
}

export function sendMessage(username: string, text: string): Promise<Message> {
  return request<Message>("/api/messages", {
    method: "POST",
    body: JSON.stringify({ username, text }),
  });
}
