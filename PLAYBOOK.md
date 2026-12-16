# PLAYBOOK — montar o kit "Claude Code por voz" do zero

Da pasta vazia ao kit funcionando, com testes. Tempo: ~30 min com o Claude Code.

## 1. Árvore

```
claude-voz20/
├── README.md · README.en.md · README.es.md
├── PLAYBOOK.md
├── LICENSE
├── kit/
│   ├── qual-voz-usar.md      # Talk to Claude × /voice × voz do chat
│   ├── pedidos-falados.md    # 32 pedidos em 5 seções
│   └── seguranca.md          # o que a voz faz e o que fica na tela
├── scripts/
│   ├── checar_voz.py         # só lê: Claude Code, login, SSH, idioma, settings
│   └── ativar_ditado.py      # liga/desliga "voice" no settings.json, com backup
├── tests/test_kit.py         # 15 testes, só biblioteca padrão
└── guia/                     # página PT/EN/ES (GitHub Pages)
```

## 2. Fontes antes do texto

Leia e anote só o que a documentação oficial diz (data de cada leitura):

- https://claude.com/changelog/voice-conversations-in-claude-code — beta, desktop e web, Pro/Max/Ultra/Team.
- https://code.claude.com/docs/en/desktop — botão Talk to Claude, End call, permissões na tela, trabalho entre sessões.
- https://code.claude.com/docs/en/voice-dictation — `/voice`, modos hold/tap, `"voice": {"enabled": true, "mode": "tap"}`,
  requisitos (login claude.ai, microfone local), idioma pela chave "language" (vazia = inglês),
  módulo nativo de áudio (arecord/SoX só de reserva no Linux), transcrição sem gastar tokens.
- https://support.claude.com/en/articles/11101966-use-voice-mode — voz do chat (outro recurso).

Regra: o que não está nessas páginas não entra como fato (ex.: limite de uso da conversa, idiomas, celular).

## 3. Prompt para o Claude Code montar os scripts

```
Crie scripts/ativar_ditado.py (Python 3, só biblioteca padrão): lê ~/.claude/settings.json (ou --arquivo),
põe "voice": {"enabled": true, "mode": hold|tap} e, se "language" estiver vazia, "portuguese"
(--idioma troca, --sem-idioma não mexe), preservando as outras chaves, faz backup .bak-<data>,
tem --desligar e --simular, e recusa JSON inválido sem mexer no arquivo (código 2).
Crie scripts/checar_voz.py: só lê; confere claude no PATH, CLAUDE_CODE_USE_BEDROCK/VERTEX/FOUNDRY (falta),
ANTHROPIC_API_KEY (atenção), SSH_CONNECTION (falta), arecord/SoX no Linux (só info), "language" vazia
(atenção: ditado em inglês), voice no settings (atenção);
imprime [OK]/[ATENÇÃO]/[FALTA] e sai 1 se faltar algo. A função checar() recebe env, sistema, which e versao
para dar para testar. Escreva tests/test_kit.py com unittest cobrindo cada caso.
```

## 4. Testar

```bash
python3 -m unittest discover -s tests -v     # 15 testes
python3 scripts/checar_voz.py                 # diagnóstico real da máquina
python3 scripts/ativar_ditado.py --simular    # mostra o que mudaria
```

## 5. Diagrama

```mermaid
flowchart LR
  V[Você fala] -->|Talk to Claude| A[App desktop / web]
  A -->|responde em voz alta| V
  A -->|pedido| S1[Sessão 1]
  A -->|pedido| S2[Sessão 2]
  S1 & S2 -->|permissão| T[Tela: você clica]
  V -->|/voice + Espaço| C[Terminal: vira texto]
```

## 6. Publicar

Guia em `guia/` (skill `projetos-landing-guia`), README nos 3 idiomas, commit + push com autor `inematds`.
Sem agendamento: o kit não roda sozinho.
