# Pedidos falados prontos para o Claude Code

Frases para dizer em voz alta numa chamada **Talk to Claude** (app desktop ou claude.ai/code). Fale como fala com
uma pessoa: o Claude responde em voz alta e passa o pedido para a sessão. Troque o que está entre `< >`.

Lembrete: permissões, aprovação de plano e perguntas de múltipla escolha **continuam na tela**. A voz pede; você
aprova clicando.

A seção 1 usa o que a documentação oficial descreve no app desktop: o Claude lista as outras sessões da aba Code,
lê o que cada uma fez, manda recado entre elas, renomeia e arquiva. Isso vale para as sessões que o app roda
(no seu computador, por SSH ou WSL), não para as da nuvem nem as do terminal.

## 1. Comandar várias sessões

- "Lista as minhas outras sessões e me diz em uma frase o que cada uma está fazendo."
- "Qual sessão mexeu no `<login>`? O que ela já fez?"
- "O que a sessão da `<API>` concluiu?"
- "Avisa a sessão de `<pagamentos>` que o formato dos dados mudou."
- "Manda para a sessão do `<site>`: troca a cor principal para grafite e mantém o resto."
- "Pede para a sessão dos testes rodar tudo de novo e me avisar se falhar."
- "Renomeia esta sessão para `<checkout novo>`."
- "Arquiva as sessões que já terminaram."

## 2. Falar sem parar o que você está fazendo

- "Estou olhando a página que você fez. O topo está apertado: dá mais respiro no título."
- "Enquanto eu reviso o e-mail, começa o rascunho do README do projeto."
- "Lê o erro que apareceu na sessão do build e me diz a causa provável."
- "O que falta para essa sessão terminar?"
- "Anota uma tarefa para depois: revisar os textos em inglês."
- "Me resume o que mudou desde a última vez que eu perguntei."

## 3. Brainstorm ouvindo em vez de lendo

- "Me dá três jeitos diferentes de organizar a tela inicial, um de cada vez, e espera eu comentar."
- "Faz o papel de cliente chato e critica essa proposta."
- "Quais são os riscos desse plano? Começa pelo maior."
- "Me pergunta o que você precisa saber antes de começar."
- "Escolhe a melhor das três ideias e me diz por quê em duas frases."
- "Transforma o que a gente conversou numa lista de tarefas e manda para uma sessão nova."

## 4. Ensaio de entrevista e apresentação

- "Faz uma entrevista para vaga de `<desenvolvedor júnior>`: uma pergunta por vez, e eu respondo falando."
- "Depois de cada resposta minha, faz uma pergunta de acompanhamento."
- "Agora me dá uma nota de 0 a 10 e o que melhorar em cada resposta."
- "Vou apresentar o projeto em dois minutos. Me interrompe se eu enrolar."
- "Faz três perguntas difíceis que um investidor faria sobre `<o produto>`."
- "Repete a pergunta que eu respondi pior e me deixa tentar de novo."

## 5. Treino de idioma

- "A partir de agora me responde só em `<inglês>`, mesmo que eu fale em português."
- "Corrige meu `<inglês>` no fim de cada frase, de leve."
- "Vamos simular uma reunião de projeto em `<espanhol>`; você é o gerente."
- "Me ensina cinco expressões que um dev usa em `<inglês>` numa daily."
- "Fala mais devagar e repete a frase difícil."
- "No fim, me dá a lista das palavras que eu errei."

Dica: para o **ditado no terminal** (/voice) sair em português, a chave `"language"` do Claude Code precisa estar em
`"portuguese"` (o `scripts/ativar_ditado.py` faz isso). Vazia, o ditado entende inglês.
