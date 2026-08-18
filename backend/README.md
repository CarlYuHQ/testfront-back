后端是 Flask，必须先安装依赖。端口自己指定，没有默认值。

```text
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
run python3 server.py 8101 as api
```

`8101` 可换成 `ports` 里任意空闲端口。也支持 `python3 server.py --port 8101`。
