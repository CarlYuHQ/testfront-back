const statusEl = document.querySelector("#status");
const listEl = document.querySelector("#list");
const countEl = document.querySelector("#count");
const form = document.querySelector("#form");
const noteEl = document.querySelector("#form-note");

function setStatus(kind, text) {
  statusEl.className = `status is-${kind}`;
  statusEl.textContent = text;
}

async function request(path, options) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json", ...(options?.headers || {}) },
    ...options,
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || `HTTP ${response.status}`);
  return data;
}

function renderPages(pages) {
  countEl.textContent = `${pages.length} 条`;
  if (!pages.length) {
    listEl.innerHTML = `<li class="muted">后端还没有页面数据</li>`;
    return;
  }
  listEl.innerHTML = pages.map((item) => `
    <li>
      <span><b>${item.title}</b><em>${item.owner}</em></span>
      <code>${item.path}</code>
    </li>
  `).join("");
}

async function load() {
  try {
    const config = await request("/config.json");
    const health = await request("/api/health");
    setStatus(
      "ok",
      `前端 :${config.port} 已把 /api 反代到 ${config.apiOrigin} · ${health.service} · ${health.pages} 条页面`,
    );
    const payload = await request("/api/pages");
    renderPages(payload.pages || []);
    form.querySelector("button").disabled = false;
  } catch (error) {
    setStatus(
      "bad",
      `前端在，但后端 API 没通。请先：cd backend && pip install -r requirements.txt && run python3 server.py <后端端口> as api`,
    );
    listEl.innerHTML = `<li class="muted">${error.message}</li>`;
    form.querySelector("button").disabled = true;
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const body = Object.fromEntries(new FormData(form).entries());
  noteEl.textContent = "";
  try {
    await request("/api/pages", { method: "POST", body: JSON.stringify(body) });
    form.reset();
    noteEl.textContent = "已写入后端，列表已刷新。";
    await load();
  } catch (error) {
    noteEl.textContent = error.message;
  }
});

load();
setInterval(load, 4000);
