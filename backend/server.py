#!/usr/bin/env python3
"""课程站点内容清单 · Flask API。先 pip install -r requirements.txt。"""
from __future__ import annotations

import argparse
import os
import sys

from flask import Flask, jsonify, request
from flask_cors import CORS

PAGES = [
    {"id": 1, "title": "课程首页", "path": "/", "owner": "信息架构"},
    {"id": 2, "title": "组织系统", "path": "/organize", "owner": "分类与层级"},
    {"id": 3, "title": "导航系统", "path": "/navigate", "owner": "全局导航"},
]

app = Flask(__name__)
CORS(app)
HOST = "0.0.0.0"
PORT = 0


@app.get("/api/health")
def health():
    return jsonify({"ok": True, "service": "content-api", "port": PORT, "pages": len(PAGES)})


@app.get("/api/pages")
def list_pages():
    return jsonify({"pages": PAGES})


@app.post("/api/pages")
def add_page():
    body = request.get_json(silent=True) or {}
    title = str(body.get("title") or "").strip()
    route = str(body.get("path") or "").strip() or "/"
    owner = str(body.get("owner") or "").strip() or "未分组"
    if not title:
        return jsonify({"error": "请填写页面标题"}), 400
    if not route.startswith("/"):
        route = "/" + route
    item = {"id": (PAGES[-1]["id"] + 1) if PAGES else 1, "title": title, "path": route, "owner": owner}
    PAGES.append(item)
    return jsonify(item), 201


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        add_help=True,
        description="内容清单 API。端口必须自己指定，没有默认值。",
    )
    parser.add_argument("port", nargs="?", type=int, help="监听端口，例如 8101")
    parser.add_argument("--port", "-p", dest="port_flag", type=int, help="同位置参数")
    parser.add_argument("--host", default=os.environ.get("HOST", "0.0.0.0"))
    return parser.parse_args()


def resolve_port(args: argparse.Namespace) -> int:
    raw = args.port_flag or args.port or os.environ.get("PORT")
    if raw is None or raw == "":
        print("请指定端口，例如：python3 server.py 8101", file=sys.stderr)
        raise SystemExit(2)
    try:
        port = int(raw)
    except (TypeError, ValueError):
        print("端口必须是数字，例如：python3 server.py 8101", file=sys.stderr)
        raise SystemExit(2)
    if port < 1024 or port > 65535:
        print("端口须在 1024 到 65535 之间。", file=sys.stderr)
        raise SystemExit(2)
    return port


def main() -> None:
    global HOST, PORT
    args = parse_args()
    HOST = args.host
    PORT = resolve_port(args)
    print(f"内容清单 API 已启动 http://{HOST}:{PORT}/")
    print("健康检查  GET /api/health")
    print("页面列表  GET /api/pages")
    print("新增页面  POST /api/pages")
    print("前端经 /api 反代到这里，请另开 web 服务。")
    app.run(host=HOST, port=PORT, debug=False, use_reloader=False)


if __name__ == "__main__":
    main()
