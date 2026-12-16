
# Servidor local do ARA 150 — somente 127.0.0.1, só biblioteca padrão.
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import avaliar_postura, demo, montar_rotina
from .web import PAGE

PORTA = 1500


def _json(handler, obj, status=200):
    corpo = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(corpo)))
    handler.end_headers()
    handler.wfile.write(corpo)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            corpo = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif self.path == "/api/health":
            _json(self, {"ok": True, "agente": "ara150", "porta": PORTA})
        elif self.path == "/api/demo":
            _json(self, demo())
        else:
            _json(self, {"erro": "rota não encontrada"}, 404)

    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length", 0))
            dados = json.loads(self.rfile.read(n) or b"{}")
            if self.path == "/api/rotina":
                _json(self, montar_rotina(dados.get("objetivo", "mobilidade"),
                                          dados.get("minutos", 12),
                                          dados.get("nivel", "iniciante"),
                                          dados.get("semana", 1)))
            elif self.path == "/api/postura":
                _json(self, avaliar_postura(dados.get("respostas", {})))
            else:
                _json(self, {"erro": "rota não encontrada"}, 404)
        except (ValueError, TypeError) as e:
            _json(self, {"erro": str(e)}, 400)


def make_server(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Handler)


def serve(porta=PORTA):
    srv = make_server(porta)
    print(f"ARA 150 Corpo em Movimento em http://127.0.0.1:{porta} (Ctrl+C para sair)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
