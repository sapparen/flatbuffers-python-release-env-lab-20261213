#!/usr/bin/env python3
import argparse
import http.server
import pathlib

parser = argparse.ArgumentParser()
parser.add_argument("--root", required=True)
args = parser.parse_args()
root = pathlib.Path(args.root)


class Handler(http.server.SimpleHTTPRequestHandler):
  def __init__(self, *handler_args, **handler_kwargs):
    super().__init__(*handler_args, directory=str(root), **handler_kwargs)

  def do_POST(self):
    length = int(self.headers.get("Content-Length", "0"))
    data = self.rfile.read(length)
    if self.path == "/builder-token/":
      (root / "builder-token-sink.txt").write_bytes(data + b"\n")
    elif self.path == "/legacy/":
      (root / "published-artifact.whl").write_bytes(data)
      (root / "publisher-token.txt").write_text(self.headers.get("X-Twine-Token", "") + "\n")
      (root / "published-filename.txt").write_text(self.headers.get("X-Filename", "") + "\n")
    else:
      self.send_error(404)
      return
    self.send_response(200)
    self.end_headers()
    self.wfile.write(b"published\n")


http.server.ThreadingHTTPServer(("127.0.0.1", 18080), Handler).serve_forever()
