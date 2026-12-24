# Claude Code por voz — kit grátis do INEMA

[![Claude Code por voz](guia/assets/banner.jpg)](https://inematds.github.io/claude-voz20/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Desde 15/12/2026 dá para **conversar por voz com o Claude Code**: você fala, ele responde em voz alta e passa o
pedido para a sessão. Está em beta no app desktop e na web (claude.ai/code), nos planos Pro, Max, Ultra e Team.
No terminal não há conversa, mas há **ditado** com o comando `/voice`, que não gasta mensagens nem tokens.

Este kit grátis, para quem usa o Claude Code, mostra onde cada voz funciona, traz 32 pedidos falados prontos em
português, as regras de segurança e dois programas simples em Python: um confere o que falta no seu computador e
outro liga o ditado. Precisa só de Python 3; a conversa por voz exige um plano pago do Claude.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/claude-voz20/guia/**

Para começar, cole na sua IA o pedido da seção "Na prática" do guia.

## Quanto custa

O guia e o kit são gratuitos. Para conversar por voz, você precisa de um plano pago do Claude (Pro, Max, Ultra ou Team): confira o preço no site oficial. O kit não usa chave de API com cobrança por uso. O ditado no terminal não gasta mensagens nem tokens.

- **🧠 IA:** O Claude responde e faz o que você pediu por voz ou texto. Esse trabalho usa o seu plano. A Anthropic não informa um limite à parte para a conversa por voz.
- **⚙️ Programa, sem IA:** Dois programas em Python rodam no seu computador: um confere o que falta e o outro liga o ditado em português. Não gastam IA.
- **🔌 Serviço externo:** O kit não pede chave de API. No ditado, o áudio vai para a Anthropic virar texto, sem gastar mensagens nem tokens. Exige login no claude.ai.

## O que vem no kit

Este kit serve para você pedir as coisas ao Claude Code falando, saber qual voz usar em cada lugar e ligar o ditado em português no terminal. Para isso, você recebe:

**As peças principais**

- **[Mapa das três vozes](kit/qual-voz-usar.md)**: compara a conversa, o ditado no terminal e a voz do chat: onde funciona, como liga, planos e custo.
- **[32 pedidos falados prontos](kit/pedidos-falados.md)**: traz frases em português para comandar sessões, ter ideias, ensaiar entrevista e treinar idioma.
- **[Regras de segurança da voz](kit/seguranca.md)**: mostra o que a voz faz, o que você ainda aprova com clique na tela e sete cuidados práticos.
- **[Programa que confere o computador](scripts/checar_voz.py)**: mostra o que falta ou merece atenção para usar o ditado, como instalação e idioma, sem mudar nada.
- **[Programa que liga o ditado](scripts/ativar_ditado.py)**: liga ou desliga o ditado e põe o português se não houver idioma, com cópia da configuração anterior.

**O que vem junto**

- **[Playbook para montar o seu](PLAYBOOK.md)**: ensina a refazer o kit do zero, com as fontes oficiais, o pedido pronto para a IA e os testes.
- **[16 testes automáticos](tests/test_kit.py)**: confere se os dois programas agem como esperado e se há cinco seções e pelo menos 30 pedidos falados.

---

## Instalação técnica

### O que tem aqui

| Arquivo | Para quê |
|---|---|
| [`kit/qual-voz-usar.md`](kit/qual-voz-usar.md) | Talk to Claude × `/voice` × voz do chat: onde, planos, custo, requisitos |
| [`kit/pedidos-falados.md`](kit/pedidos-falados.md) | 32 pedidos prontos em português: várias sessões, brainstorm, ensaio, idioma |
| [`kit/seguranca.md`](kit/seguranca.md) | O que a voz faz e o que continua na tela (permissões) |
| [`scripts/checar_voz.py`](scripts/checar_voz.py) | Confere o que falta: Claude Code, login, SSH, idioma do ditado, ditado ligado |
| [`scripts/ativar_ditado.py`](scripts/ativar_ditado.py) | Liga o `/voice` e o idioma português no `settings.json`, com backup (modo hold ou tap) |

### Começo rápido

```bash
git clone https://github.com/inematds/claude-voz20 && cd claude-voz20
python3 scripts/checar_voz.py            # o que falta nesta máquina
python3 scripts/ativar_ditado.py --simular   # mostra o que mudaria
python3 scripts/ativar_ditado.py         # liga o ditado (segurar Espaço para falar)
```

Precisa só de Python 3. O `ativar_ditado.py` também põe o idioma do ditado em português (`"language": "portuguese"`; vazio = inglês; a mesma chave muda o idioma das respostas do Claude). No Linux, o SoX só é necessário se o `/voice` pedir.
Para a conversa por voz: abra o Claude Code no app desktop ou em claude.ai/code e clique em **Talk to Claude**.

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Ver se a máquina está pronta | `python3 scripts/checar_voz.py` | ⚙️ script |
| 2 | Ligar o ditado no terminal | `python3 scripts/ativar_ditado.py [--modo tap]` | ⚙️ script |
| 3 | Conferir dentro do Claude Code | `/voice` no prompt | 🧠 você |
| 4 | Conversar por voz | botão **Talk to Claude** (desktop/web) | 🧠 você |
| 5 | Usar os pedidos prontos | `kit/pedidos-falados.md` | 🧠 você |
| 6 | Aprovar permissões na tela | clique, nunca por voz | 🧠 você |
| 7 | Rodar os testes do kit (16) | `python3 -m unittest discover -s tests -v` | ⚙️ script |

## Fontes oficiais

- https://claude.com/changelog/voice-conversations-in-claude-code
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/voice-dictation
- https://support.claude.com/en/articles/11101966-use-voice-mode

Mais conteúdo grátis em https://inema.club · Licença MIT.
