# Qual voz usar em cada lugar

Três recursos de voz diferentes, que se confundem fácil. Conferido nas páginas oficiais em 16/12/2026.

| | Talk to Claude (conversa) | `/voice` (ditado) | Voz do chat |
|---|---|---|---|
| Onde | Claude Code no **app desktop** e na **web** (claude.ai/code) | Claude Code no **terminal** (CLI) e na extensão do VS Code | Claude no celular, desktop e web (chat comum) |
| O que faz | você fala, o Claude **responde em voz alta** e passa o pedido para a sessão; no app desktop ele também enxerga e avisa as outras sessões do app | você fala, vira **texto no prompt**; a resposta continua escrita | conversa por voz no chat |
| Como liga | botão **Talk to Claude** na caixa do prompt; desliga em **End call** | `/voice` (ou `scripts/ativar_ditado.py`); segurar Espaço (hold) ou tocar (tap) | ícone de onda sonora |
| Planos | Pro, Max, Ultra e Team (**beta**) | precisa de login claude.ai | todos os planos |
| Custo | não documentado à parte | a transcrição **não gasta mensagens nem tokens** | conta nos limites do plano |
| Não funciona | celular não citado; trabalho entre sessões só no app desktop | com API key, Bedrock, Vertex; por SSH; em sessão na nuvem | — |
| Requisito | o botão aparece aos poucos para as contas | microfone local; idioma: chave `"language"` (vazia = inglês) | — |

Observação sobre o Linux: o ditado grava por um módulo próprio do Claude Code. Só se ele não carregar é que entra o
`arecord` ou o SoX; se faltar, o `/voice` mostra o comando para instalar.

## Quando usar cada um

- **Vai comandar várias sessões, ou quer falar enquanto olha outra coisa** → Talk to Claude.
- **Vive no terminal e só quer parar de digitar prompts longos** → `/voice`.
- **Conversa fora do código** (ideia, estudo, idioma no celular) → voz do chat.

## Fontes oficiais

- Changelog "Voice conversations in Claude Code" (15/12/2026): https://claude.com/changelog/voice-conversations-in-claude-code
- Claude Code desktop, chamada de voz e trabalho entre sessões: https://code.claude.com/docs/en/desktop
- Ditado por voz no terminal: https://code.claude.com/docs/en/voice-dictation
- Voz do chat: https://support.claude.com/en/articles/11101966-use-voice-mode
