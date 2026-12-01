import { useCallback, useEffect, useState, type FormEvent } from "react";
import { fetchInfo, fetchMessages, sendMessage, type AppInfo, type Message } from "./api";

const USERNAME_KEY = "cicd-chat-username";

function formatTime(iso: string): string {
  try {
    return new Date(iso).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  } catch {
    return "";
  }
}

export default function App() {
  const [info, setInfo] = useState<AppInfo | null>(null);
  const [messages, setMessages] = useState<Message[]>([]);
  const [username, setUsername] = useState(() => localStorage.getItem(USERNAME_KEY) ?? "");
  const [text, setText] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [sending, setSending] = useState(false);

  const loadMessages = useCallback(async () => {
    const data = await fetchMessages();
    setMessages(data.messages);
  }, []);

  useEffect(() => {
    let cancelled = false;

    async function boot() {
      try {
        const [appInfo] = await Promise.all([fetchInfo(), loadMessages()]);
        if (!cancelled) {
          setInfo(appInfo);
          setError(null);
        }
      } catch (err) {
        if (!cancelled) {
          setError(err instanceof Error ? err.message : "Could not reach API");
        }
      }
    }

    void boot();
    const timer = window.setInterval(() => {
      void loadMessages().catch(() => undefined);
    }, 3000);

    return () => {
      cancelled = true;
      window.clearInterval(timer);
    };
  }, [loadMessages]);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    const trimmedUser = username.trim();
    const trimmedText = text.trim();
    if (!trimmedUser || !trimmedText) return;

    setSending(true);
    setError(null);
    try {
      localStorage.setItem(USERNAME_KEY, trimmedUser);
      await sendMessage(trimmedUser, trimmedText);
      setText("");
      await loadMessages();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Send failed");
    } finally {
      setSending(false);
    }
  }

  return (
    <main className="shell">
      <header className="header">
        <div>
          <p className="brand">CI/CD Chat</p>
          <p className="tagline">FastAPI + React practice app for modern delivery</p>
        </div>
        <p className="badge">
          {info ? `${info.environment} · v${info.version}` : "loading…"}
        </p>
      </header>

      <section className="chat-panel" aria-label="Chat messages">
        {error ? <p className="error">{error}</p> : null}
        <ul className="messages">
          {messages.length === 0 && !error ? (
            <li className="empty">No messages yet. Be the first.</li>
          ) : (
            messages.map((message) => (
              <li key={message.id}>
                <div className="meta">
                  <span className="user">{message.username}</span>
                  <span>{formatTime(message.created_at)}</span>
                </div>
                <div>{message.text}</div>
              </li>
            ))
          )}
        </ul>
      </section>

      <form className="composer" onSubmit={onSubmit} autoComplete="off">
        <label className="sr-only" htmlFor="username">
          Username
        </label>
        <input
          id="username"
          name="username"
          type="text"
          maxLength={32}
          placeholder="Your name"
          value={username}
          onChange={(event) => setUsername(event.target.value)}
          required
        />
        <label className="sr-only" htmlFor="text">
          Message
        </label>
        <input
          id="text"
          name="text"
          type="text"
          maxLength={500}
          placeholder="Say something…"
          value={text}
          onChange={(event) => setText(event.target.value)}
          required
        />
        <button type="submit" disabled={sending}>
          {sending ? "Sending…" : "Send"}
        </button>
      </form>
    </main>
  );
}
