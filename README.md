# 课程站点内容清单

前后端分离的小例子。前端页面自己不会存数据，必须先启动后端 API，再启动前端静态页。

| 服务 | 目录 | 端口 | 作用 |
|---|---|---|---|
| 后端 API | `backend/` | **8787** | 提供 `/api/health`、`/api/pages` |
| 前端页面 | `frontend/` | **8786** | 展示清单，向后端增删页面 |

前端用当前主机名拼接 `http://主机:8787`。后端没开时，页面顶部会显示「连不上后端」。

## 在知构开发舱里启动

```text
git clone git@github.com:CarlYuHQ/testfront-back.git
cd testfront-back/backend
run python3 server.py as api
cd ../frontend
run python3 -m http.server 8786 as web
```

查看：

```text
app
app logs api
app logs web
```

浏览器打开：

- 前端：`http://主机:8786/`
- 后端健康检查：`http://主机:8787/api/health`

停掉：

```text
app stop web
app stop api
```

## 本机直接跑

```bash
python3 backend/server.py
python3 -m http.server 8786 --directory frontend --bind 0.0.0.0
```
