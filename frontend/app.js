const API_BASE = window.location.origin; // Change this if your API runs on another host/port.
const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const sendButton = document.getElementById("send-button");
const messagesEl = document.getElementById("messages");
const sessionList = document.getElementById("session-list");
const welcomeTemplate = document.getElementById("welcome").cloneNode(true);
let currentSessionId = localStorage.getItem("ai_chathub_session") || null;
let busy = false;

/* ---------- Safe rendering: every piece of text goes in through textContent, never innerHTML ---------- */

function appendInline(el, text) {
  // Splits on **bold** and `code` spans; everything else stays plain text.
  text.split(/(\*\*[^*]+\*\*|`[^`]+`)/).forEach(part => {
    if (!part) return;
    if (part.length > 4 && part.startsWith("**") && part.endsWith("**")) {
      const strong = document.createElement("strong");
      strong.textContent = part.slice(2, -2);
      el.appendChild(strong);
    } else if (part.length > 2 && part.startsWith("`") && part.endsWith("`")) {
      const code = document.createElement("code");
      code.textContent = part.slice(1, -1);
      el.appendChild(code);
    } else {
      el.appendChild(document.createTextNode(part));
    }
  });
}

function renderMarkdown(container, text) {
  let paragraph = [];
  let list = null;
  let listTag = null;
  const flushParagraph = () => {
    if (paragraph.length) {
      const p = document.createElement("p");
      appendInline(p, paragraph.join(" "));
      container.appendChild(p);
      paragraph = [];
    }
  };
  const flushList = () => {
    if (list) { container.appendChild(list); list = null; listTag = null; }
  };
  text.replace(/\r\n/g, "\n").split("\n").forEach(raw => {
    const line = raw.trim();
    if (!line) { flushParagraph(); flushList(); return; }
    const item = line.match(/^([-*•]|\d+\.)\s+(.*)$/);
    if (item) {
      flushParagraph();
      const tag = /\d/.test(item[1]) ? "ol" : "ul";
      if (list && listTag !== tag) flushList();
      if (!list) { list = document.createElement(tag); listTag = tag; }
      const li = document.createElement("li");
      appendInline(li, item[2]);
      list.appendChild(li);
    } else {
      flushList();
      paragraph.push(line);
    }
  });
  flushParagraph();
  flushList();
}

function addMessage(role, content) {
  document.getElementById("welcome")?.remove();
  const row = document.createElement("div");
  row.className = `message ${role}`;
  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.textContent = role === "user" ? "You" : "✦";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  if (role === "assistant") {
    bubble.classList.add("markdown");
    renderMarkdown(bubble, content);
  } else {
    bubble.textContent = content;
  }
  row.append(avatar, bubble);
  messagesEl.appendChild(row);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return row;
}

function setBubble(bubble, content, role = "assistant") {
  bubble.replaceChildren();
  if (role === "assistant") renderMarkdown(bubble, content);
  else bubble.textContent = content;
}

function setBusy(value) { busy = value; sendButton.disabled = value; input.disabled = value; }

/* ---------- Sessions ---------- */

function resetToNewChat() {
  currentSessionId = null;
  localStorage.removeItem("ai_chathub_session");
  messagesEl.replaceChildren();
  messagesEl.appendChild(welcomeTemplate.cloneNode(true));
  bindSuggestions();
}

async function refreshSessions() {
  try {
    const response = await fetch(`${API_BASE}/sessions`);
    if (!response.ok) return;
    const data = await response.json();
    sessionList.replaceChildren();
    data.sessions.forEach(session => {
      const label = session.title || session.last_message || "New conversation";
      const row = document.createElement("div");
      row.className = "session-row";

      const button = document.createElement("button");
      button.className = "session-item" + (session.id === currentSessionId ? " active" : "");
      button.textContent = label;
      button.title = label;
      button.addEventListener("click", () => loadSession(session.id));

      const remove = document.createElement("button");
      remove.className = "session-delete";
      remove.textContent = "×";
      remove.title = "Delete conversation";
      remove.setAttribute("aria-label", "Delete conversation");
      remove.addEventListener("click", () => deleteSession(session.id));

      row.append(button, remove);
      sessionList.appendChild(row);
    });
  } catch (error) { console.error("Could not load sessions", error); }
}

async function loadSession(id) {
  try {
    const response = await fetch(`${API_BASE}/sessions/${id}/messages`);
    if (response.status === 404) {
      // Stored session no longer exists (deleted or database reset): start fresh instead of erroring on every load.
      if (id === currentSessionId) resetToNewChat();
      refreshSessions();
      return;
    }
    if (!response.ok) throw new Error("Could not load this conversation.");
    const data = await response.json();
    currentSessionId = id;
    localStorage.setItem("ai_chathub_session", id);
    messagesEl.replaceChildren();
    data.messages.forEach(item => addMessage(item.role, item.content));
    refreshSessions();
  } catch (error) { addMessage("assistant", error.message); }
}

async function deleteSession(id) {
  if (!confirm("Delete this conversation? This cannot be undone.")) return;
  try {
    const response = await fetch(`${API_BASE}/sessions/${id}`, { method: "DELETE" });
    if (!response.ok && response.status !== 404) throw new Error("Could not delete this conversation.");
    if (id === currentSessionId) resetToNewChat();
    refreshSessions();
  } catch (error) { addMessage("assistant", error.message); }
}

/* ---------- Chat ---------- */

async function sendMessage(message) {
  if (!message.trim() || busy) return;
  addMessage("user", message.trim());
  input.value = ""; input.style.height = "auto"; setBusy(true);
  const typing = addMessage("assistant", "Thinking…");
  const bubble = typing.querySelector(".bubble");
  bubble.classList.add("typing");
  try {
    const response = await fetch(`${API_BASE}/chat`, {
      method: "POST", headers: {"Content-Type":"application/json"},
      body: JSON.stringify({message: message.trim(), session_id: currentSessionId})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || `Request failed (${response.status})`);
    currentSessionId = data.session_id;
    localStorage.setItem("ai_chathub_session", currentSessionId);
    bubble.classList.remove("typing");
    setBubble(bubble, data.reply, "assistant");
    document.getElementById("provider-label").textContent = `${data.provider} mode`;
    await refreshSessions();
  } catch (error) {
    bubble.classList.remove("typing");
    setBubble(bubble, `Sorry, something went wrong: ${error.message}`, "error");
  } finally { setBusy(false); input.focus(); }
}

function bindSuggestions() {
  document.querySelectorAll(".suggestion").forEach(button =>
    button.addEventListener("click", () => sendMessage(button.dataset.prompt)));
}

form.addEventListener("submit", event => { event.preventDefault(); sendMessage(input.value); });
input.addEventListener("keydown", event => {
  if (event.key === "Enter" && !event.shiftKey) { event.preventDefault(); form.requestSubmit(); }
});
input.addEventListener("input", () => { input.style.height = "auto"; input.style.height = `${Math.min(input.scrollHeight,150)}px`; });
document.getElementById("new-chat").addEventListener("click", () => { resetToNewChat(); refreshSessions(); });
bindSuggestions();

(async () => {
  try {
    const health = await fetch(`${API_BASE}/health`).then(r => r.json());
    document.getElementById("provider-label").textContent = `${health.provider} mode`;
  } catch (_) {}
  await refreshSessions();
  if (currentSessionId) await loadSession(currentSessionId);
})();
