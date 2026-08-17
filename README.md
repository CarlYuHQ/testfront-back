# 课程站点内容清单

前后端分离，**都要先装依赖再启动**。前端不直接打后端端口，而是把 `/api` 反代过去；后端没开时，页面会提示连不上。

| 服务 | 目录 | 依赖 | 端口 | 启动 |
|---|---|---|---|---|
| 后端 API | `backend/` | `pip install -r requirements.txt` | **8787** | `python3 server.py` |
| 前端页面 | `frontend/` | `npm install` | **8786** | `npm start` |

## 在知构开发舱

```text
git clone git@github.com:CarlYuHQ/testfront-back.git
cd testfront-back/backend
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
run python3 server.py as api
cd ../frontend
cp config.env.example config.env
npm install
run npm start as web
```

查看：

```text
app
app logs api
app logs web
```

浏览器：

- 前端 `http://主机:8786/`
- 后端 `http://主机:8787/api/health`

停掉：`app stop web` 然后 `app stop api`。

## 本机

```bash
python3 -m pip install -r backend/requirements.txt
python3 backend/server.py
cd frontend && cp config.env.example config.env && npm install && npm start
```
