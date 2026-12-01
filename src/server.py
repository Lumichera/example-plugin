#!/usr/bin/env python3
"""示例插件的最小服务：只实现健康检查端点 /model/status。

这是 Registry 管线试点，不做任何实际 AI 推理；状态端点明确报告
not_ready，避免被 服务端 当作可用的 FaceDetect 实例路由请求。
"""
import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/model/status":
            body = json.dumps({
                "status": "not_ready",
                "model_loaded": False,
                "detail": "example-plugin pilot stub: no model, pipeline test only",
            }).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, required=True)
    ap.add_argument("--token", default="")
    args = ap.parse_args()
    HTTPServer((args.host, args.port), Handler).serve_forever()
