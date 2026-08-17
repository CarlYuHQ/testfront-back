#!/usr/bin/env python3
"""课程站点内容清单 · Flask API。先 pip install -r requirements.txt。"""
from __future__ import annotations

import os

from flask import Flask, jsonify, request
from flask_cors import CORS

HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "8787"))

PAGES = [
    {"id": 1, "title": "课程首页", "path": "/", "owner": "信息架构"},
    {"id": 2, "title": "组织系统", "path": "/organize", "owner": "分类与层级"},
    {"id": 3, "title": "导航系统", "path": "/navigate", "owner": "全局导航"},
]

app = Flask(__name__)
CORS(app)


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


def main() -> None:
    print(f"内容清单 API 已启动 http://{HOST}:{PORT}/")
    print("健康检查  GET /api/health")
    print("页面列表  GET /api/pages")
    print("新增页面  POST /api/pages")
    print("前端经 /api 反代到这里，请另开 web 服务。")
    app.run(host=HOST, port=PORT, debug=False, use_reloader=False)


if __name__ == "__main__":
    main()
