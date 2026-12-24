# Claude Code by Voice — a free kit from INEMA

[![Claude Code by Voice](guia/assets/banner-en.jpg)](https://inematds.github.io/claude-voz20/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Since 15/12/2026, you can **have a voice conversation with Claude Code**. You speak, Claude replies aloud, and it passes your request to the session. The feature is in beta in the desktop app and on the web (claude.ai/code) for Pro, Max, Ultra, and Team plans. In the terminal, the `/voice` command provides **dictation** without using messages or tokens.

This free kit for Claude Code users shows where each voice feature works and includes 32 ready-to-use spoken prompts in Portuguese, safety rules, and two simple Python scripts. One checks what your computer still needs, and the other enables dictation. The scripts require only Python 3. Voice conversations require a paid Claude plan.

## 📖 User guide

Full guide (landing page and step-by-step instructions) at **https://inematds.github.io/claude-voz20/guia/en/**

To get started, paste the prompt from the guide’s “In Practice” section into your AI assistant.

## How much it costs

The guide and the kit are free. For voice conversations, you need a paid Claude plan (Pro, Max, Ultra, or Team): check the price on the official site. The kit doesn't use a pay-as-you-go API key. Dictation in the terminal doesn't use messages or tokens.

- **🧠 AI:** Claude replies and does what you asked by voice or text. This work uses your plan. Anthropic doesn't list a separate limit for voice conversations.
- **⚙️ Software, no AI:** Two Python programs run on your computer: one checks what's missing, and the other turns on dictation in Portuguese. They don't use AI.
- **🔌 External service:** The kit doesn't ask for an API key. With dictation, the audio goes to Anthropic to be turned into text, without using messages or tokens. It requires signing in to claude.ai.

## What’s in the kit

This kit helps you give Claude Code prompts by voice, choose the right way to use voice in each situation, and turn on Portuguese dictation in the terminal. Here’s what you get:

**Main components**

- **[Three ways to use voice (in Portuguese)](kit/qual-voz-usar.md)**: compares live conversation, terminal dictation, and voice in regular chat, covering where each works, how to get started, which plans include it, and what it costs.
- **[32 ready-to-use voice prompts](kit/pedidos-falados.md)**: gives you prompts in Portuguese for directing sessions, brainstorming, practicing for interviews, and learning a language.
- **[Voice safety rules (in Portuguese)](kit/seguranca.md)**: explains what voice can do, which actions you still approve on screen, and seven practical precautions.
- **[Program that checks your computer](scripts/checar_voz.py)**: checks whether anything is missing or needs attention before you use dictation, including installation and language settings, without making changes.
- **[Program that turns on dictation](scripts/ativar_ditado.py)**: turns dictation on or off, sets the language to Portuguese if none is set, and backs up your previous settings.

**What else is included**

- **[Playbook for building your own kit (in Portuguese)](PLAYBOOK.md)**: shows you how to rebuild the kit from scratch using the official sources, a ready-to-use prompt for the AI, and the tests.
- **[16 automated tests](tests/test_kit.py)**: checks that both programs work as expected and that the kit includes five sections and at least 30 voice prompts.

---

## Technical setup

### What’s included

| File | Purpose |
|---|---|
| [`kit/qual-voz-usar.md`](kit/qual-voz-usar.md) (in Portuguese) | Compares where Talk to Claude, `/voice`, and chat voice mode work, which plans support them, what they cost, and what they require |
| [`kit/pedidos-falados.md`](kit/pedidos-falados.md) (in Portuguese) | 32 ready-to-use prompts in Portuguese for working across sessions, brainstorming, rehearsing, and setting the language |
| [`kit/seguranca.md`](kit/seguranca.md) (in Portuguese) | Explains what you can do by voice and which permissions you still approve on screen |
| [`scripts/checar_voz.py`](scripts/checar_voz.py) | Checks Claude Code, sign-in, SSH, the dictation language, and whether dictation is enabled |
| [`scripts/ativar_ditado.py`](scripts/ativar_ditado.py) | Backs up `settings.json`, enables `/voice` in hold or tap mode, and sets the language to Portuguese |

### Quick start

```bash
git clone https://github.com/inematds/claude-voz20 && cd claude-voz20
python3 scripts/checar_voz.py            # what this machine is missing
python3 scripts/ativar_ditado.py --simular   # shows what would change
python3 scripts/ativar_ditado.py         # turns on dictation (hold Space to talk)
```

You only need Python 3. The `ativar_ditado.py` script also sets the dictation language to Portuguese (`"language": "portuguese"`). An empty value defaults to English. The same setting changes the language of Claude’s replies. On Linux, you only need SoX if `/voice` asks for it.

To start a voice conversation, open Claude Code in the desktop app or at claude.ai/code and click **Talk to Claude**.

## The process from start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Check whether your computer is ready | `python3 scripts/checar_voz.py` | ⚙️ script |
| 2 | Enable dictation in the terminal | `python3 scripts/ativar_ditado.py [--modo tap]` | ⚙️ script |
| 3 | Check dictation in Claude Code | `/voice` at the prompt | 🧠 you |
| 4 | Start a voice conversation | **Talk to Claude** button (desktop/web) | 🧠 you |
| 5 | Use the ready-to-use prompts | `kit/pedidos-falados.md` | 🧠 you |
| 6 | Approve permissions on screen | Click to approve. Never approve by voice. | 🧠 you |
| 7 | Run the kit’s tests (16) | `python3 -m unittest discover -s tests -v` | ⚙️ script |

## Official sources

- https://claude.com/changelog/voice-conversations-in-claude-code
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/voice-dictation
- https://support.claude.com/en/articles/11101966-use-voice-mode

More free content at https://inema.club · MIT License.