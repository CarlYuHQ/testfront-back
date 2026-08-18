const fs = require("fs");
const path = require("path");
const express = require("express");
const { createProxyMiddleware } = require("http-proxy-middleware");

function loadEnv() {
  const file = path.join(__dirname, "config.env");
  if (!fs.existsSync(file)) return;
  for (const line of fs.readFileSync(file, "utf8").split("\n")) {
    const match = line.match(/^([A-Z_][A-Z0-9_]*)=(.*)$/);
    if (match && process.env[match[1]] === undefined) {
      process.env[match[1]] = match[2].trim();
    }
  }
}

function flag(name) {
  const key = `--${name}`;
  const eq = process.argv.find((token) => token.startsWith(`${key}=`));
  if (eq) return eq.slice(key.length + 1);
  const index = process.argv.indexOf(key);
  if (index >= 0 && process.argv[index + 1] && !process.argv[index + 1].startsWith("-")) {
    return process.argv[index + 1];
  }
  return "";
}

function parsePort(raw, label) {
  const port = Number(raw);
  if (!Number.isInteger(port) || port < 1024 || port > 65535) {
    console.error(`${label} 必须自己指定，例如：node server.js --port 8100 --api 8101`);
    process.exit(2);
  }
  return port;
}

function parseApi(raw) {
  const text = String(raw || "").trim();
  if (/^\d+$/.test(text)) return `http://127.0.0.1:${parsePort(text, "后端端口")}`;
  if (/^https?:\/\//.test(text)) return text.replace(/\/$/, "");
  console.error("后端地址请写成端口号或 URL，例如：--api 8101");
  process.exit(2);
}

loadEnv();

const PORT = parsePort(flag("port") || process.env.PORT, "前端端口");
const HOST = flag("host") || process.env.HOST || "0.0.0.0";
const API_ORIGIN = parseApi(flag("api") || process.env.API || process.env.API_ORIGIN);

const app = express();
app.get("/config.json", (_req, res) => {
  res.json({ apiOrigin: API_ORIGIN, proxy: "/api", port: PORT });
});
app.use(
  "/api",
  createProxyMiddleware({
    target: API_ORIGIN,
    changeOrigin: true,
    logLevel: "warn",
  }),
);
app.use(express.static(__dirname));

app.listen(PORT, HOST, () => {
  console.log(`前端已启动 http://${HOST}:${PORT}/`);
  console.log(`静态页来自本目录，/api 反代到 ${API_ORIGIN}`);
  console.log("若列表为空或提示连不上后端，先启动 backend：run python3 server.py 8101 as api");
});
