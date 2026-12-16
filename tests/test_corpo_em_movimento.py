
import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from corpo_em_movimento.core import (avaliar_postura, demo, grafico_svg,
                                     montar_rotina, progressao,
                                     segundos_ajustados)
from corpo_em_movimento.server import make_server
from corpo_em_movimento.web import PAGE


class NucleoTest(unittest.TestCase):
    def test_rotina_respeita_tempo_pedido(self):
        r = montar_rotina("mobilidade", 12, "iniciante", 1)
        self.assertLessEqual(r["total_segundos"], 12 * 60 + 30)
        self.assertGreaterEqual(r["total_segundos"], 11 * 60)
        self.assertGreater(len(r["passos"]), 8)

    def test_rotina_deterministica(self):
        self.assertEqual(montar_rotina("postura", 10), montar_rotina("postura", 10))

    def test_objetivos_e_niveis(self):
        for obj in ("mobilidade", "postura", "alongamento", "energia"):
            self.assertTrue(montar_rotina(obj, 8)["passos"])
        self.assertGreater(segundos_ajustados(60, "avancado", 1),
                           segundos_ajustados(60, "iniciante", 1))

    def test_progressao_semanal_com_teto(self):
        self.assertLess(segundos_ajustados(100, "intermediario", 1),
                        segundos_ajustados(100, "intermediario", 4))
        self.assertEqual(segundos_ajustados(100, "intermediario", 9),
                         segundos_ajustados(100, "intermediario", 12))
        self.assertEqual(len(progressao(4)), 4)

    def test_validacao(self):
        for args in [("x", 10, "iniciante", 1), ("mobilidade", 1, "iniciante", 1),
                     ("mobilidade", 10, "pro", 1), ("mobilidade", 10, "iniciante", 99)]:
            with self.assertRaises(ValueError):
                montar_rotina(*args)

    def test_postura(self):
        tudo = avaliar_postura({k: True for k in
                                ("pes_no_chao", "joelhos_90", "lombar_apoiada",
                                 "tela_na_altura", "cotovelos_90", "pausas")})
        self.assertEqual(tudo["pontos"], 100)
        self.assertEqual(tudo["dicas"], [])
        nada = avaliar_postura({})
        self.assertEqual(nada["pontos"], 0)
        self.assertEqual(len(nada["dicas"]), 6)
        with self.assertRaises(ValueError):
            avaliar_postura({"inventado": True})

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(demo(), demo())
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("segundos por região", grafico_svg())
        self.assertIn("Pare se doer", demo()["rotina"]["ressalva"])


class ServidorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = make_server(0)
        cls.porta = cls.srv.server_address[1]
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def _get(self, rota):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{rota}") as r:
            return r.status, r.read().decode()

    def _post(self, rota, dados):
        req = urllib.request.Request(f"http://127.0.0.1:{self.porta}{rota}",
                                     data=json.dumps(dados).encode(),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read())

    def test_health(self):
        _, corpo = self._get("/api/health")
        self.assertEqual(json.loads(corpo), {"ok": True, "agente": "ara150", "porta": 1500})

    def test_pagina_e_demo(self):
        _, pagina = self._get("/")
        self.assertIn("Corpo em Movimento", pagina)
        self.assertIn("Pare se doer", pagina)
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["agente"], "ara150")

    def test_post_rotina_e_postura(self):
        status, r = self._post("/api/rotina", {"objetivo": "energia", "minutos": 6})
        self.assertEqual(status, 200)
        self.assertTrue(r["passos"])
        _, p = self._post("/api/postura", {"respostas": {"pausas": True}})
        self.assertEqual(p["pontos"], 20)

    def test_pagina_tem_temporizador(self):
        self.assertIn("relogio", PAGE)
        self.assertIn("/api/rotina", PAGE)


if __name__ == "__main__":
    unittest.main()
