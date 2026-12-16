
# CLI do ARA 150 — Corpo em Movimento.
import json
import sys

from . import __version__
from .core import demo, grafico_svg, montar_rotina
from .server import PORTA, serve

AJUDA = """ARA 150 — Corpo em Movimento (postura, mobilidade e exercícios para iniciantes)

Uso:
  ara150 demo                  rotina demo determinística (12 min, mobilidade)
  ara150 rotina <perfil.json>  monta rotina a partir de {objetivo,minutos,nivel,semana}
  ara150 grafico [arquivo]     gera o gráfico SVG (padrão: assets/grafico.svg)
  ara150 serve                 interface web em http://127.0.0.1:1500
  ara150 --version             versão

Conteúdo educacional: pare se doer."""


def _imprimir_rotina(r):
    print(f"Rotina de {r['objetivo']} · {r['nivel']} · semana {r['semana']} · "
          f"{r['total_minutos']} min ({len(r['passos'])} exercícios, "
          f"transição de {r['transicao_segundos']}s entre eles)")
    for i, p in enumerate(r["passos"], 1):
        volta = f" ({p['volta']}ª volta)" if p.get("volta", 1) > 1 else ""
        print(f"  {i:2d}. {p['nome']}{volta} — {p['segundos']}s · {p['regiao']} · intensidade {p['intensidade']}/3")
        print(f"      {p['instrucao']}")
    print("Regiões:", ", ".join(f"{k} {v}s" for k, v in r["segundos_por_regiao"].items()))
    print(r["ressalva"])


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help", "ajuda"):
        print(AJUDA)
        return 0
    cmd = argv[0]
    try:
        if cmd == "--version":
            print(f"ara150 {__version__}")
        elif cmd == "demo":
            d = demo()
            print(f"ARA 150 · Corpo em Movimento · demo {d['data_referencia']}")
            _imprimir_rotina(d["rotina"])
            p = d["postura"]
            print(f"\nPostura do exemplo: {p['pontos']}/100 ({p['faixa']})")
            for dica in p["dicas"]:
                print("  -", dica)
        elif cmd == "rotina":
            if len(argv) < 2:
                print("uso: ara150 rotina <perfil.json>", file=sys.stderr)
                return 2
            with open(argv[1], encoding="utf-8") as f:
                perfil = json.load(f)
            _imprimir_rotina(montar_rotina(perfil.get("objetivo", "mobilidade"),
                                           perfil.get("minutos", 12),
                                           perfil.get("nivel", "iniciante"),
                                           perfil.get("semana", 1)))
        elif cmd == "grafico":
            destino = argv[1] if len(argv) > 1 else "assets/grafico.svg"
            with open(destino, "w", encoding="utf-8") as f:
                f.write(grafico_svg())
            print(f"gráfico escrito em {destino}")
        elif cmd == "serve":
            serve(PORTA)
        else:
            print(f"comando desconhecido: {cmd}\n\n{AJUDA}", file=sys.stderr)
            return 2
    except (ValueError, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0
