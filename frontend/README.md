前端是 Express：静态页 + 把 `/api` 反代到后端。必须先 `npm install`。端口自己指定，没有默认值。

```text
npm install
run node server.js --port 8100 --api 8101 as web
```

`--port` 是页面端口，`--api` 是后端端口（或完整 URL）。两个都要写。

也可以 `npm start -- --port 8100 --api 8101`。可选的 `config.env` 写法见 `config.env.example`，命令行优先。
