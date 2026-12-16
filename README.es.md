# Claude Code por voz — kit gratuito de INEMA

[![Claude Code por voz](guia/assets/banner-es.jpg)](https://inematds.github.io/claude-voz20/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Desde el 15/12/2026 puedes **conversar por voz con Claude Code**. Tú hablas, Claude responde en voz alta y envía la
solicitud a la sesión. La función está en beta en la aplicación de escritorio y en la web (claude.ai/code), en los planes Pro, Max, Ultra y Team.
En la terminal, el comando `/voice` activa el **dictado** sin consumir mensajes ni tokens.

Este kit gratuito para quienes usan Claude Code explica dónde funciona cada opción de voz e incluye 32 solicitudes
en portugués listas para decir en voz alta, las reglas de seguridad y dos programas sencillos en Python. Uno comprueba
qué le falta a tu equipo y el otro activa el dictado. El kit solo requiere Python 3. La conversación por voz requiere un plan de pago de Claude.

## 📖 Guía de uso

La guía completa incluye la página de presentación y las instrucciones paso a paso. **https://inematds.github.io/claude-voz20/guia/es/**

Para empezar, pega en tu IA la solicitud de la sección «En la práctica» de la guía.

---

## Instalación técnica

### Qué incluye el kit

| Archivo | Para qué sirve |
|---|---|
| [`kit/qual-voz-usar.md`](kit/qual-voz-usar.md) (en portugués) | Compara Talk to Claude, `/voice` y la voz del chat por disponibilidad, planes, coste y requisitos |
| [`kit/pedidos-falados.md`](kit/pedidos-falados.md) (en portugués) | 32 solicitudes listas para usar en portugués, con ejemplos para varias sesiones, lluvia de ideas, ensayos e idiomas |
| [`kit/seguranca.md`](kit/seguranca.md) (en portugués) | Explica qué puedes hacer por voz y qué permisos debes aprobar en pantalla |
| [`scripts/checar_voz.py`](scripts/checar_voz.py) | Comprueba si tienes Claude Code, si has iniciado sesión, si usas SSH, si tienes SoX y si el dictado está activo |
| [`scripts/ativar_ditado.py`](scripts/ativar_ditado.py) | Activa `/voice` en `settings.json` y crea una copia de seguridad (modo hold o tap) |

### Inicio rápido

```bash
git clone https://github.com/inematds/claude-voz20 && cd claude-voz20
python3 scripts/checar_voz.py            # o que falta nesta máquina
python3 scripts/ativar_ditado.py --simular   # mostra o que mudaria
python3 scripts/ativar_ditado.py         # liga o ditado (segurar Espaço para falar)
```

Solo necesitas Python 3. En Linux, el dictado graba con **SoX** (`sudo apt install sox`).
Para conversar por voz, abre Claude Code en la aplicación de escritorio o en claude.ai/code y haz clic en **Talk to Claude**.

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Comprobar si el equipo está listo | `python3 scripts/checar_voz.py` | ⚙️ script |
| 2 | Activar el dictado en la terminal | `python3 scripts/ativar_ditado.py [--modo tap]` | ⚙️ script |
| 3 | Comprobarlo dentro de Claude Code | `/voice` en el campo de entrada | 🧠 tú |
| 4 | Conversar por voz | botón **Talk to Claude** (escritorio/web) | 🧠 tú |
| 5 | Usar las solicitudes preparadas | `kit/pedidos-falados.md` (en portugués) | 🧠 tú |
| 6 | Aprobar permisos en pantalla | haz clic, nunca por voz | 🧠 tú |
| 7 | Ejecutar las pruebas del kit | `python3 -m unittest discover -s tests -v` | ⚙️ script |

## Fuentes oficiales

- https://claude.com/changelog/voice-conversations-in-claude-code
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/voice-dictation
- https://support.claude.com/en/articles/11101966-use-voice-mode

Más contenido gratuito en https://inema.club · Licencia MIT.