# Regras de segurança da voz no Claude Code

## O que a voz faz
- Abre sessões, manda pedidos para elas, pergunta o andamento e pede correções.
- Lê o que as outras sessões fizeram e troca mensagens entre elas (sessões locais do app desktop; não as do
  terminal, da extensão do VS Code nem da nuvem).

## O que continua na tela (documentação oficial)
- **Pedido de permissão** (rodar comando, mexer em arquivo): você clica.
- **Aprovação de plano**: você clica.
- **Pergunta de múltipla escolha**: você clica.

Ou seja: falar "pode apagar" não apaga nada sozinho. Se uma permissão aparecer, **leia antes de aprovar**, mesmo no
meio da conversa.

## Cuidados práticos
1. **Diga o nome da sessão** quando tiver várias abertas ("na sessão do site…"): pedido vago pode ir para a errada.
2. **Peça para repetir** antes de algo grande: "me diz o que você vai fazer antes de começar".
3. **Ambiente com gente em volta**: a voz responde em voz alta. Não fale senha, token ou dado de cliente.
4. **Interrompa à vontade**: começar a falar corta a resposta. "Para" e "fica quieto" funcionam.
5. **Ao terminar, End call.** O trabalho das sessões continua; a conversa volta para texto.
6. **No terminal**, o `/voice` manda o áudio para a Anthropic transcrever (não é local). Organização pode desligar
   o recurso por política.
7. **Controlar o computador por voz** (abrir navegador, clicar) é lento: use a voz para pedir e conversar, não
   para pilotar o mouse.
