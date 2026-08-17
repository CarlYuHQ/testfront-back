#!/usr/bin/env python3
"""课程站点内容清单 · 后端 API。只使用标准库，开发舱里直接 python3 server.py。"""
from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "8787"))

PAGES = [
    {"id": 1, "title": "课程首页", "path": "/", "owner": "信息架构"},
    {"id": 2, "title": "组织系统", "path": "/organize", "owner": "分类与层级"},
    {"id": 3, "title": "导航系统", "path": "/navigate", "owner": "全局导航"},
]


def dumps(payload: object) -> bytes:
    return json.dumps(payload, ensure_ascii=False).encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args: object) -> None:
        print(f"{self.address_string()} {fmt % args}")

    def _cors(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def _json(self, code: int, payload: object) -> None:
        body = dumps(payload)
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self._cors()
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self) -> None:  # noqa: N802
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path.rstrip("/") or "/"
        if path in {"/", "/api/health"}:
            self._json(200, {"ok": True, "service": "content-api", "port": PORT, "pages": len(PAGES)})
            return
        if path == "/api/pages":
            self._json(200, {"pages": PAGES})
            return
        self._json(404, {"error": "没有这个接口", "path": path})

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path.rstrip("/") or "/"
        if path != "/api/pages":
            self._json(404, {"error": "没有这个接口", "path": path})
            return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._json(400, {"error": "请提交 JSON"})
            return
        title = str(body.get("title") or "").strip()
        route = str(body.get("path") or "").strip() or "/"
        owner = str(body.get("owner") or "").strip() or "未分组"
        if not title:
            self._json(400, {"error": "请填写页面标题"})
            return
        if not route.startswith("/"):
            route = "/" + route
        item = {"id": (PAGES[-1]["id"] + 1) if PAGES else 1, "title": title, "path": route, "owner": owner}
        PAGES.append(item)
        self._json(201, item)


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"内容清单 API 已启动 http://{HOST}:{PORT}/")
    print("健康检查  GET /api/health")
    print("页面列表  GET /api/pages")
    print("新增页面  POST /api/pages")
    print("前端需要单独启动，默认端口 8786。")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("后端已停止")


if __name__ == "__main__":
    main()
