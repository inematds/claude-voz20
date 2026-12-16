# Claude Code by Voice — Free INEMA Kit

[![Claude Code by Voice](guia/assets/banner-en.jpg)](https://inematds.github.io/claude-voz20/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What It Is

Since 15/12/2026, you can **have a voice conversation with Claude Code**. You speak, it replies aloud, and it
passes your request to the session. The feature is in beta in the desktop app and on the web (claude.ai/code)
for the Pro, Max, Ultra, and Team plans. In the terminal, the `/voice` command provides **dictation** without
using any messages or tokens.

This free kit for Claude Code users shows where each voice feature works. It includes 32 ready-to-use spoken
prompts in Portuguese, safety rules, and two simple Python scripts. One checks what your computer still needs,
and the other enables dictation. The kit only requires Python 3. Voice conversations require a paid Claude plan.

## 📖 User Guide

Full guide with a landing page and step-by-step instructions at **https://inematds.github.io/claude-voz20/guia/en/**

To get started, paste the prompt from the guide’s “In Practice” section into your AI assistant.

---

## Technical Setup

### What’s Included

| File | Purpose |
|---|---|
| [`kit/qual-voz-usar.md`](kit/qual-voz-usar.md) (in Portuguese) | Compares Talk to Claude, `/voice`, and chat voice mode by availability, plans, cost, and requirements |
| [`kit/pedidos-falados.md`](kit/pedidos-falados.md) (in Portuguese) | 32 ready-to-use prompts in Portuguese for working across sessions, brainstorming, rehearsing, and using different languages |
| [`kit/seguranca.md`](kit/seguranca.md) (in Portuguese) | Explains what voice can do and which actions still require on-screen permission |
| [`scripts/checar_voz.py`](scripts/checar_voz.py) | Checks for Claude Code, sign-in, SSH, SoX, and whether dictation is enabled |
| [`scripts/ativar_ditado.py`](scripts/ativar_ditado.py) | Backs up `settings.json` and enables `/voice` in hold or tap mode |

### Quick Start

```bash
git clone https://github.com/inematds/claude-voz20 && cd claude-voz20
python3 scripts/checar_voz.py            # o que falta nesta máquina
python3 scripts/ativar_ditado.py --simular   # mostra o que mudaria
python3 scripts/ativar_ditado.py         # liga o ditado (segurar Espaço para falar)
```

The scripts only require Python 3. On Linux, dictation uses **SoX** to record audio (`sudo apt install sox`).
To start a voice conversation, open Claude Code in the desktop app or at claude.ai/code and click **Talk to Claude**.

## The Process, from Start to Finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Check whether your computer is ready | `python3 scripts/checar_voz.py` | ⚙️ script |
| 2 | Enable dictation in the terminal | `python3 scripts/ativar_ditado.py [--modo tap]` | ⚙️ script |
| 3 | Check dictation in Claude Code | `/voice` at the prompt | 🧠 you |
| 4 | Start a voice conversation | **Talk to Claude** button (desktop/web) | 🧠 you |
| 5 | Use the ready-to-use prompts | `kit/pedidos-falados.md` (in Portuguese) | 🧠 you |
| 6 | Approve permissions on screen | Click to approve. Never approve by voice. | 🧠 you |
| 7 | Run the kit’s tests | `python3 -m unittest discover -s tests -v` | ⚙️ script |

## Official Sources

- https://claude.com/changelog/voice-conversations-in-claude-code
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/voice-dictation
- https://support.claude.com/en/articles/11101966-use-voice-mode

More free content at https://inema.club · MIT License.