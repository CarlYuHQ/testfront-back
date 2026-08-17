前端是 Express：静态页 + 把 `/api` 反代到后端。必须先 `npm install`。

```text
cp config.env.example config.env   # 已有可跳过
npm install
run npm start as web
```

`config.env` 里 `API_ORIGIN` 指向后端，默认 `http://127.0.0.1:8787`。改端口就改 `PORT`。
