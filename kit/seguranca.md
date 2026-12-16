# Regras de segurança da voz no Claude Code

## O que a voz faz
- Passa o seu pedido para a sessão e responde em voz alta.
- No app desktop: lista as outras sessões da aba Code, lê o que cada uma fez, manda recado entre elas, renomeia e
  arquiva (só as sessões que o app roda; não as do terminal, da extensão do VS Code nem da nuvem).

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
4. **Pedido errado? Diga logo.** Na voz do chat, a ajuda oficial diz que basta começar a falar para o Claude parar e
   ouvir. Na chamada do Claude Code a documentação ainda não descreve isso: se ele seguir, corrija em seguida.
5. **Ao terminar, End call.** O trabalho das sessões continua; a conversa volta para texto.
6. **No terminal**, o `/voice` manda o áudio para a Anthropic transcrever (não é local). Organização pode desligar
   o recurso por política.
7. **A voz não substitui o controle do computador.** A documentação descreve a chamada como um jeito de pedir e
   ouvir; para o Claude mexer em outros programas, use os recursos próprios de controle do computador.
