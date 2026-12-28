# DIO Agent na Prática

Desafio de Projeto da [DIO](https://dio.me): configure o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e use as skills dele para estudar, praticar e planejar a sua carreira.

Repositório base: [digitalinnovationone/dio-agent-na-pratica](https://github.com/digitalinnovationone/dio-agent-na-pratica)

## O que foi feito

Segui os quatro passos do desafio, conversando com o DIO Agent a partir dos prompts do README base, adaptando os exemplos à minha situação real de estudos:

1. **Configure** — o agente se apresentou e explicou como pode ajudar.
2. **Estudar** — pedi a explicação do conceito de skill de um agente de IA.
3. **Praticar** — usei o exemplo do desafio de somar de 1 até N e destravei com uma dica, sem resposta pronta.
4. **Planejar** — montei um plano para concluir o Bootcamp Accenture – Python para Análise e Automação de Dados (32 de 39 atividades concluídas) até 06/01/2027 e me inscrever no Bradesco – Agentes de IA do Zero à Prática até 07/01/2027, último dia de inscrição.

As conversas completas estão em [`conversas/`](conversas/) e os prints de cada passo em [`prints/`](prints/). Os prints são gerados a partir das transcrições pelo script [`scripts/gerar_prints.py`](scripts/gerar_prints.py).

Três palavras que resumem a experiência:

- **Agente:** um chatbot responde perguntas; o agente lê, planeja e executa passos junto com você.
- **Harness:** o programa onde o agente roda, a "sala" onde a conversa acontece.
- **Skill:** uma habilidade do agente, escrita como um guia passo a passo. Não é preciso chamar a skill pelo nome: pela conversa, o agente escolhe a certa sozinho.

---

## Minha entrega

### Configure

![Print do DIO Agent se apresentando](prints/01-configure.png)

Transcrição: [`conversas/01-configure.md`](conversas/01-configure.md)

### Estudar

![Print da explicação do conceito de skill](prints/02-estudar.png)

Transcrição: [`conversas/02-estudar.md`](conversas/02-estudar.md)

### Praticar

![Print da dica que destravou o desafio de código](prints/03-praticar.png)

Transcrição: [`conversas/03-praticar.md`](conversas/03-praticar.md)

### Planejar

![Print do plano de estudos](prints/04-planejar.png)

Transcrição: [`conversas/04-planejar.md`](conversas/04-planejar.md)

### Como foi para você

O que mais me chamou a atenção foi o agente escolher a skill sozinho a partir da conversa: ao pedir uma explicação, ele seguiu o roteiro de partir do meu nível, usar analogia e checar o entendimento; ao pedir ajuda no desafio, ele deu uma dica gradual em vez da resposta pronta, e o rastreamento volta a volta deixou o erro óbvio. No planejamento, o plano saiu ancorado na minha situação real, com a data de inscrição do próximo bootcamp mandando no cronograma, e não um plano genérico.

Adaptação: em vez do Google Antigravity, rodei o DIO Agent no harness que já uso no dia a dia, lendo o `AGENTS.md` e as skills do repositório do agente. As conversas foram registradas em texto na pasta `conversas/` e os prints gerados a partir delas, para a entrega ficar legível e sem dados pessoais.
