#!/usr/bin/env python3
"""Confere o que falta para usar voz com o Claude Code nesta máquina. Só lê; não instala nada.

Baseado na doc oficial (dezembro de 2026):
  - Ditado no terminal (/voice): https://code.claude.com/docs/en/voice-dictation
    precisa de login claude.ai (não funciona com API key, Bedrock, Vertex) e microfone local
    (não funciona em sessão na nuvem nem por SSH). O áudio usa um módulo nativo; no Linux, se ele
    não carregar, o Claude Code usa o arecord (ALSA) ou o rec (SoX) como reserva.
    O idioma do ditado é a chave "language" do settings; vazia = inglês.
  - Conversa por voz (Talk to Claude): app desktop e web, planos Pro/Max/Ultra/Team, beta.
    https://code.claude.com/docs/en/desktop

Uso: python3 scripts/checar_voz.py [--settings ~/.claude/settings.json]
Saída: uma linha por item, OK / ATENÇÃO / FALTA, e o resumo no fim. Código de saída 0 = nada faltando.
"""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


IDIOMAS = {"cs": "czech", "da": "danish", "nl": "dutch", "en": "english", "fr": "french", "de": "german",
           "el": "greek", "hi": "hindi", "id": "indonesian", "it": "italian", "ja": "japanese", "ko": "korean",
           "no": "norwegian", "pl": "polish", "pt": "portuguese", "ru": "russian", "es": "spanish",
           "sv": "swedish", "tr": "turkish", "uk": "ukrainian"}  # lista oficial do ditado (voice-dictation, 16/12/2026)


def idioma_valido(v: str) -> bool:
    v = str(v).strip().lower()
    return v in IDIOMAS or v in IDIOMAS.values() or v.split("-")[0] in IDIOMAS


def versao_claude():
    exe = shutil.which("claude")
    if not exe:
        return None
    try:
        r = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=20)
        return (r.stdout or r.stderr).strip() or "?"
    except Exception:
        return "?"


def checar(settings: Path, env=None, sistema=None, which=shutil.which, versao=versao_claude):
    env = os.environ if env is None else env
    sistema = sistema or platform.system()
    itens = []

    v = versao()
    itens.append(("OK", f"Claude Code instalado ({v})") if v else
                 ("FALTA", "comando `claude` não encontrado no PATH (instale o Claude Code)"))

    if any(env.get(k) for k in ("CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX", "CLAUDE_CODE_USE_FOUNDRY")):
        itens.append(("FALTA", "Claude Code configurado para Bedrock/Vertex/Foundry: o /voice exige login claude.ai"))
    elif env.get("ANTHROPIC_API_KEY"):
        itens.append(("ATENÇÃO", "ANTHROPIC_API_KEY definida: se o login for por API key, o /voice não funciona (precisa de login claude.ai)"))
    else:
        itens.append(("OK", "sem API key/Bedrock no ambiente (o /voice usa o login claude.ai)"))

    if env.get("SSH_CONNECTION") or env.get("SSH_TTY"):
        itens.append(("FALTA", "sessão por SSH: o /voice precisa do microfone local; rode o Claude Code na máquina com microfone"))
    else:
        itens.append(("OK", "sessão local (não é SSH)"))

    if sistema == "Linux":
        if which("arecord") or which("rec") or which("sox"):
            itens.append(("OK", "gravação de reserva no Linux encontrada (arecord ou SoX)"))
        else:
            itens.append(("INFO", "sem arecord/SoX: normalmente não precisa (o Claude Code grava por um módulo próprio); "
                                  "se o /voice disser que precisa do SoX, instale com o comando que ele mostrar"))

    voz, idioma = None, None
    if settings.exists():
        try:
            d = json.loads(settings.read_text(encoding="utf-8") or "{}") or {}
            voz, idioma = d.get("voice"), d.get("language")
        except json.JSONDecodeError:
            itens.append(("ATENÇÃO", f"{settings} não é JSON válido"))
    if not idioma or str(idioma).lower() in ("en", "english"):
        itens.append(("ATENÇÃO", "idioma do ditado = inglês (chave \"language\" vazia): para ditar em português, "
                                 "rode scripts/ativar_ditado.py ou ponha \"language\": \"portuguese\" em /config"))
    elif not idioma_valido(idioma):
        itens.append(("ATENÇÃO", f"idioma {idioma!r} fora da lista do ditado: o /voice volta para inglês; use \"portuguese\" ou \"pt\""))
    else:
        itens.append(("OK", f"idioma do ditado: {idioma}"))
    if isinstance(voz, dict) and voz.get("enabled"):
        itens.append(("OK", f"ditado ligado no settings.json (modo {voz.get('mode', 'padrão')})"))
    else:
        itens.append(("ATENÇÃO", "ditado não ligado no settings.json: rode scripts/ativar_ditado.py ou use /voice dentro do Claude Code"))

    itens.append(("INFO", "conversa por voz (Talk to Claude) é no app desktop ou em claude.ai/code, planos Pro/Max/Ultra/Team, beta"))
    return itens


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Confere o que falta para usar voz com o Claude Code")
    ap.add_argument("--settings", type=Path, default=Path.home() / ".claude" / "settings.json")
    a = ap.parse_args(argv)
    itens = checar(a.settings.expanduser())
    for nivel, texto in itens:
        print(f"[{nivel}] {texto}")
    falta = sum(1 for n, _ in itens if n == "FALTA")
    atencao = sum(1 for n, _ in itens if n == "ATENÇÃO")
    print(f"\nresumo: {falta} faltando, {atencao} para olhar")
    return 1 if falta else 0


if __name__ == "__main__":
    sys.exit(main())
