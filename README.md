# 课程站点内容清单

前后端分离，**都要先装依赖再启动**。端口**没有默认值**，启动时自己指定。前端不直接打后端端口，而是把 `/api` 反代过去；后端没开时，页面会提示连不上。

| 服务 | 目录 | 依赖 | 启动 |
|---|---|---|---|
| 后端 API | `backend/` | `pip install -r requirements.txt` | `python3 server.py <端口>` |
| 前端页面 | `frontend/` | `npm install` | `node server.js --port <前端> --api <后端>` |

## 在知构开发舱

先 `ports` 看空闲号（须在 8100–8299）。下面用 `8100` 做前端、`8101` 做后端，可换成你选的号。

```text
git clone git@github.com:CarlYuHQ/testfront-back.git
cd testfront-back/backend
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
run python3 server.py 8101 as api
cd ../frontend
npm install
run node server.js --port 8100 --api 8101 as web
```

`--api 8101` 表示反代到本机 `http://127.0.0.1:8101`。也可以写成 `--api http://127.0.0.1:8101`。

查看：

```text
apps
app logs api
app logs web
```

浏览器打开 `http://主机:8100/`。后端探活：`http://主机:8101/api/health`。

停掉：`app stop web` 然后 `app stop api`。

## 本机

```bash
python3 -m pip install -r backend/requirements.txt
python3 backend/server.py 8101
cd frontend && npm install && node server.js --port 8100 --api 8101
```
