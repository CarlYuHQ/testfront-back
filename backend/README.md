后端是标准库 HTTP 服务，不需要 pip。默认绑定 `0.0.0.0:8787`。

```text
run python3 server.py as api
```

- `GET /api/health`
- `GET /api/pages`
- `POST /api/pages`  body: `{"title":"搜索系统","path":"/search","owner":"检索"}`
