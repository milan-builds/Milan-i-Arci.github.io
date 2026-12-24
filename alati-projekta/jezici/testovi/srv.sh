curl -s -o /dev/null localhost:8123 || (cd /home/user/Milan-i-Arci.github.io && setsid nohup python3 -c "
import http.server as h
class H(h.SimpleHTTPRequestHandler):
  def end_headers(s): s.send_header('Cache-Control','no-store'); super().end_headers()
  def log_message(s,*a): pass
h.ThreadingHTTPServer(('',8123),H).serve_forever()" >/dev/null 2>&1 &) ; sleep 1
