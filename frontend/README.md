前端只提供静态页。默认端口 8786。

```text
run python3 -m http.server 8786 as web
```

页面会请求 `http://当前主机:8787/api/pages`。请先启动 `backend/server.py`。
