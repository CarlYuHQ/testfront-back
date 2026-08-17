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

loadEnv();

const PORT = Number(process.env.PORT || 8786);
const HOST = process.env.HOST || "0.0.0.0";
const API_ORIGIN = process.env.API_ORIGIN || "http://127.0.0.1:8787";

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
  console.log("若列表为空或提示连不上后端，先启动 backend：run python3 server.py as api");
});
