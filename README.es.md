# Claude Code por voz — kit gratuito de INEMA

[![Claude Code por voz](guia/assets/banner-es.jpg)](https://inematds.github.io/claude-voz20/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Desde el 15/12/2026 puedes **conversar por voz con Claude Code**. Tú hablas, Claude responde en voz alta y pasa
la petición a la sesión. Está en beta en la aplicación de escritorio y en la web (claude.ai/code), en los planes
Pro, Max, Ultra y Team. En la terminal puedes usar el **dictado** con el comando `/voice`, que no consume mensajes
ni tokens. La conversación por voz está disponible en la aplicación de escritorio y en la web.

Este kit gratuito para quienes usan Claude Code muestra dónde funciona cada modalidad de voz e incluye 32 peticiones
listas para dictar en portugués, las reglas de seguridad y dos programas sencillos en Python. Uno comprueba qué le
falta a tu equipo y el otro activa el dictado. Para usar el kit solo necesitas Python 3. La conversación por voz
requiere un plan de pago de Claude.

## 📖 Guía de uso

Guía completa con página de presentación e instrucciones paso a paso  
**https://inematds.github.io/claude-voz20/guia/es/**

Para empezar, pega en tu IA la petición de la sección «En la práctica» de la guía.

## Cuánto cuesta

La guía y el kit son gratuitos. Para conversar por voz, necesitas un plan de pago de Claude (Pro, Max, Ultra o Team): consulta el precio en el sitio oficial. El kit no usa clave de API con cobro por uso. El dictado en la terminal no gasta mensajes ni tokens.

- **🧠 IA:** Claude responde y hace lo que le pediste por voz o por texto. Ese trabajo usa tu plan. Anthropic no informa un límite aparte para la conversación por voz.
- **⚙️ Programa, sin IA:** Dos programas en Python se ejecutan en tu computadora: uno revisa qué falta y el otro activa el dictado en portugués. No gastan IA.
- **🔌 Servicio externo:** El kit no pide clave de API. En el dictado, el audio va a Anthropic para convertirse en texto, sin gastar mensajes ni tokens. Requiere iniciar sesión en claude.ai.

## Qué incluye el kit

Este kit te ayuda a pedirle cosas a Claude Code por voz, saber qué opción de voz usar en cada caso y activar el dictado en portugués en la terminal. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Guía de las tres formas de usar la voz (en portugués)](kit/qual-voz-usar.md)**: compara la conversación por voz, el dictado en la terminal y la voz del chat habitual: dónde funciona cada opción, cómo se activa, en qué planes está disponible y cuánto cuesta.
- **[32 instrucciones listas para decir](kit/pedidos-falados.md)**: incluye frases en portugués para dar instrucciones a tus sesiones, generar ideas, ensayar entrevistas y practicar idiomas.
- **[Reglas de seguridad al usar la voz (en portugués)](kit/seguranca.md)**: explica qué puedes hacer por voz y qué sigues aprobando con un clic en pantalla, y ofrece siete consejos prácticos de seguridad.
- **[Programa que revisa tu computadora](scripts/checar_voz.py)**: revisa sin hacer cambios qué te falta o qué debes revisar para usar el dictado, como la instalación y la configuración del idioma.
- **[Programa que activa el dictado](scripts/ativar_ditado.py)**: activa o desactiva el dictado, configura el portugués si no hay ningún idioma elegido y guarda una copia de la configuración anterior.

**Qué más incluye**

- **[Guía paso a paso para crear tu propio kit (en portugués)](PLAYBOOK.md)**: te enseña a crear el kit desde cero, con las fuentes oficiales, la instrucción lista para darle a la IA y las pruebas.
- **[16 pruebas automáticas](tests/test_kit.py)**: comprueba que los dos programas funcionen como se espera y que el kit tenga cinco secciones y al menos 30 instrucciones listas para decir.

---

## Instalación técnica

### Qué incluye

| Archivo | Para qué sirve |
|---|---|
| [`kit/qual-voz-usar.md`](kit/qual-voz-usar.md) (en portugués) | Compara Talk to Claude, `/voice` y la voz del chat por disponibilidad, planes, coste y requisitos |
| [`kit/pedidos-falados.md`](kit/pedidos-falados.md) (en portugués) | 32 peticiones listas para usar en portugués sobre varias sesiones, lluvia de ideas, ensayos e idiomas |
| [`kit/seguranca.md`](kit/seguranca.md) (en portugués) | Explica qué puedes hacer por voz y qué permisos debes aprobar en pantalla |
| [`scripts/checar_voz.py`](scripts/checar_voz.py) | Comprueba Claude Code, el inicio de sesión, SSH, el idioma del dictado y si el dictado está activado |
| [`scripts/ativar_ditado.py`](scripts/ativar_ditado.py) | Activa `/voice` y configura el portugués en `settings.json`, con copia de seguridad (modo hold o tap) |

### Inicio rápido

```bash
git clone https://github.com/inematds/claude-voz20 && cd claude-voz20
python3 scripts/checar_voz.py            # lo que le falta a esta máquina
python3 scripts/ativar_ditado.py --simular   # muestra lo que cambiaría
python3 scripts/ativar_ditado.py         # activa el dictado (mantén Espacio para hablar)
```

Solo necesitas Python 3. El script `ativar_ditado.py` también configura el idioma del dictado en portugués con
`"language": "portuguese"`. Si dejas el valor vacío, se usa el inglés. La misma clave cambia el idioma de las
respuestas de Claude. En Linux, SoX solo hace falta si `/voice` lo solicita.

Para conversar por voz, abre Claude Code en la aplicación de escritorio o en claude.ai/code y haz clic en **Talk to Claude**.

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Comprobar si el equipo está listo | `python3 scripts/checar_voz.py` | ⚙️ script |
| 2 | Activar el dictado en la terminal | `python3 scripts/ativar_ditado.py [--modo tap]` | ⚙️ script |
| 3 | Comprobarlo en Claude Code | `/voice` en el prompt | 🧠 tú |
| 4 | Conversar por voz | botón **Talk to Claude** (escritorio/web) | 🧠 tú |
| 5 | Usar las peticiones listas para dictar | `kit/pedidos-falados.md` (en portugués) | 🧠 tú |
| 6 | Aprobar permisos en pantalla | haz clic, nunca por voz | 🧠 tú |
| 7 | Ejecutar las pruebas del kit (16) | `python3 -m unittest discover -s tests -v` | ⚙️ script |

## Fuentes oficiales

- https://claude.com/changelog/voice-conversations-in-claude-code
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/voice-dictation
- https://support.claude.com/en/articles/11101966-use-voice-mode

Más contenido gratuito en https://inema.club · Licencia MIT.