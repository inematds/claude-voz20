#!/usr/bin/env python3
"""Liga (ou desliga) o ditado por voz /voice do Claude Code no terminal, editando o settings.json com backup.

Doc oficial: https://code.claude.com/docs/en/voice-dictation
  config: "voice": {"enabled": true, "mode": "hold" | "tap"}
  idioma: o ditado usa a chave "language" do settings; vazia = inglês. Português = "portuguese" (ou "pt").
  Atenção: a mesma chave também muda o idioma das respostas escritas do Claude.

Uso:
  python3 scripts/ativar_ditado.py                 # liga no modo hold (segurar Espaço para falar)
  python3 scripts/ativar_ditado.py --modo tap      # liga no modo tap (toca para começar e para parar)
  python3 scripts/ativar_ditado.py --desligar      # enabled = false
  python3 scripts/ativar_ditado.py --simular       # só mostra o que mudaria
  python3 scripts/ativar_ditado.py --arquivo .claude/settings.json   # settings do projeto
  python3 scripts/ativar_ditado.py --idioma spanish   # outro idioma do ditado
  python3 scripts/ativar_ditado.py --sem-idioma       # não mexe na chave "language"

Idioma: se "language" estiver vazia, grava "portuguese" (sem isso o ditado sai em inglês).
Se já houver um idioma, ele é mantido, a não ser que você passe --idioma.

Não instala nada e não chama API. Preserva todas as outras chaves do arquivo.
"""
import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

PADRAO = Path.home() / ".claude" / "settings.json"


def aplicar(dados: dict, modo: str, ligar: bool, idioma=None, mexer_idioma=True) -> dict:
    novo = dict(dados)
    if ligar and mexer_idioma:
        if idioma:
            novo["language"] = idioma
        elif not novo.get("language"):
            novo["language"] = "portuguese"
    voz = dict(novo.get("voice") or {})
    voz["enabled"] = ligar
    if ligar:
        voz["mode"] = modo
    novo["voice"] = voz
    return novo


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--arquivo", type=Path, default=PADRAO, help=f"settings.json (padrão {PADRAO})")
    ap.add_argument("--modo", choices=["hold", "tap"], default="hold")
    ap.add_argument("--desligar", action="store_true")
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--idioma", help='idioma do ditado (ex.: portuguese, pt, spanish). Padrão: portuguese se estiver vazio')
    ap.add_argument("--sem-idioma", action="store_true", help='não mexe na chave "language"')
    a = ap.parse_args(argv)

    arq = a.arquivo.expanduser()
    dados = {}
    if arq.exists():
        texto = arq.read_text(encoding="utf-8").strip()
        if texto:
            try:
                dados = json.loads(texto)
            except json.JSONDecodeError as e:
                print(f"erro: {arq} não é JSON válido ({e}). Nada foi alterado.", file=sys.stderr)
                return 2
        if not isinstance(dados, dict):
            print(f"erro: {arq} não é um objeto JSON. Nada foi alterado.", file=sys.stderr)
            return 2

    novo = aplicar(dados, a.modo, not a.desligar, a.idioma, not a.sem_idioma)
    antes, depois = dados.get("voice"), novo["voice"]
    print(f"arquivo: {arq}")
    print(f"voice antes : {json.dumps(antes, ensure_ascii=False)}")
    print(f"voice depois: {json.dumps(depois, ensure_ascii=False)}")
    if dados.get("language") != novo.get("language"):
        print(f"language: {dados.get('language')!r} -> {novo.get('language')!r} "
              "(idioma do ditado; também muda o idioma das respostas escritas do Claude)")
    if antes == depois and dados.get("language") == novo.get("language"):
        print("nada a mudar.")
        return 0
    if a.simular:
        print("(simulação: nada gravado)")
        return 0

    arq.parent.mkdir(parents=True, exist_ok=True)
    if arq.exists():
        bak = arq.with_name(arq.name + ".bak-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
        shutil.copy2(arq, bak)
        print(f"backup: {bak}")
    arq.write_text(json.dumps(novo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if a.desligar:
        print("ditado desligado.")
    else:
        dica = "segure Espaço para falar" if a.modo == "hold" else "toque no atalho para começar e de novo para parar"
        print(f"ditado ligado (modo {a.modo}: {dica}). Abra o Claude Code e use /voice para conferir.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
