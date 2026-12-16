"""Testes do kit claude-voz20. Rodar: python3 -m unittest discover -s tests -v"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

import ativar_ditado  # noqa: E402
import checar_voz  # noqa: E402


class AtivarDitado(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.arq = self.tmp / "settings.json"

    def test_liga_preservando_chaves(self):
        self.arq.write_text(json.dumps({"model": "opus", "permissions": {"allow": ["Bash(ls)"]}}))
        self.assertEqual(ativar_ditado.main(["--arquivo", str(self.arq)]), 0)
        d = json.loads(self.arq.read_text())
        self.assertEqual(d["voice"], {"enabled": True, "mode": "hold"})
        self.assertEqual(d["language"], "portuguese")
        self.assertEqual(d["model"], "opus")
        self.assertEqual(d["permissions"], {"allow": ["Bash(ls)"]})
        self.assertEqual(len(list(self.tmp.glob("settings.json.bak-*"))), 1)

    def test_modo_tap_e_desligar(self):
        ativar_ditado.main(["--arquivo", str(self.arq), "--modo", "tap"])
        self.assertEqual(json.loads(self.arq.read_text())["voice"], {"enabled": True, "mode": "tap"})
        ativar_ditado.main(["--arquivo", str(self.arq), "--desligar"])
        self.assertFalse(json.loads(self.arq.read_text())["voice"]["enabled"])

    def test_idioma_existente_mantido_e_troca(self):
        self.arq.write_text(json.dumps({"language": "japanese"}))
        ativar_ditado.main(["--arquivo", str(self.arq)])
        self.assertEqual(json.loads(self.arq.read_text())["language"], "japanese")
        ativar_ditado.main(["--arquivo", str(self.arq), "--idioma", "spanish"])
        self.assertEqual(json.loads(self.arq.read_text())["language"], "spanish")

    def test_sem_idioma(self):
        self.arq.write_text("{}")
        ativar_ditado.main(["--arquivo", str(self.arq), "--sem-idioma"])
        self.assertNotIn("language", json.loads(self.arq.read_text()))

    def test_simular_nao_grava(self):
        self.arq.write_text("{}")
        ativar_ditado.main(["--arquivo", str(self.arq), "--simular"])
        self.assertEqual(self.arq.read_text(), "{}")

    def test_json_invalido_nao_mexe(self):
        self.arq.write_text("{quebrado")
        self.assertEqual(ativar_ditado.main(["--arquivo", str(self.arq)]), 2)
        self.assertEqual(self.arq.read_text(), "{quebrado")

    def test_arquivo_novo(self):
        novo = self.tmp / "sub" / "settings.json"
        self.assertEqual(ativar_ditado.main(["--arquivo", str(novo)]), 0)
        self.assertTrue(json.loads(novo.read_text())["voice"]["enabled"])


class ChecarVoz(unittest.TestCase):
    def rodar(self, env, sistema="Linux", tem_sox=True, settings=None):
        s = Path(tempfile.mkdtemp()) / "settings.json"
        if settings is not None:
            s.write_text(json.dumps(settings))
        return dict((t, n) for n, t in checar_voz.checar(
            s, env=env, sistema=sistema, which=lambda c: "/usr/bin/" + c if tem_sox else None,
            versao=lambda: "2.1 (Claude Code)"))

    def niveis(self, r):
        return list(r.values())

    def test_tudo_ok(self):
        r = self.rodar({}, settings={"voice": {"enabled": True, "mode": "hold"}, "language": "portuguese"})
        self.assertNotIn("FALTA", self.niveis(r))
        self.assertNotIn("ATENÇÃO", self.niveis(r))

    def test_sem_sox_no_linux_nao_e_falta(self):
        r = self.rodar({}, tem_sox=False, settings={"voice": {"enabled": True}, "language": "pt"})
        self.assertNotIn("FALTA", self.niveis(r))
        self.assertTrue(any("arecord/SoX" in t and n == "INFO" for t, n in r.items()))

    def test_idioma_vazio_avisa(self):
        r = self.rodar({}, settings={"voice": {"enabled": True}})
        self.assertTrue(any("idioma do ditado = inglês" in t and n == "ATENÇÃO" for t, n in r.items()))

    def test_idioma_fora_da_lista(self):
        r = self.rodar({}, settings={"voice": {"enabled": True}, "language": "klingon"})
        self.assertTrue(any("fora da lista" in t and n == "ATENÇÃO" for t, n in r.items()))
        r = self.rodar({}, settings={"voice": {"enabled": True}, "language": "pt-BR"})
        self.assertTrue(any("idioma do ditado: pt-BR" in t for t in r))

    def test_mac_nao_pede_sox(self):
        r = self.rodar({}, sistema="Darwin", tem_sox=False)
        self.assertFalse(any("SoX" in t for t in r))

    def test_bedrock_e_ssh(self):
        r = self.rodar({"CLAUDE_CODE_USE_BEDROCK": "1", "SSH_CONNECTION": "x"})
        faltas = [t for t, n in r.items() if n == "FALTA"]
        self.assertTrue(any("Bedrock" in t for t in faltas))
        self.assertTrue(any("SSH" in t for t in faltas))

    def test_api_key_atencao(self):
        r = self.rodar({"ANTHROPIC_API_KEY": "x"})
        self.assertTrue(any("API key" in t and n == "ATENÇÃO" for t, n in r.items()))


class Conteudo(unittest.TestCase):
    def test_pedidos_tem_cinco_secoes_e_30_frases(self):
        texto = (RAIZ / "kit" / "pedidos-falados.md").read_text()
        self.assertEqual(texto.count("\n## "), 5)
        self.assertGreaterEqual(sum(1 for l in texto.splitlines() if l.startswith("- \"")), 30)

    def test_sem_credito_da_referencia(self):
        for f in list((RAIZ / "kit").glob("*.md")) + [RAIZ / "README.md"]:
            self.assertNotIn("Chase", f.read_text(), f)


if __name__ == "__main__":
    unittest.main()
