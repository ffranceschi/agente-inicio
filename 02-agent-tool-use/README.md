# 2. Agent loop com tool use

## Conceito

Um "agente" de IA, no sentido mais básico, é um modelo que pode pedir para executar ações (ferramentas) e usar o resultado dessas ações para continuar a resposta. O Claude não executa nada sozinho — ele *pede* para você (o código) executar, e você devolve o resultado.

Este exemplo define duas ferramentas simples:
- `calculadora`: avalia expressões matemáticas.
- `hora_atual`: retorna a data/hora do sistema.

E implementa o loop manual do agente, para deixar visível cada etapa:

```
enquanto a resposta pedir uma ferramenta:
    Claude decide chamar uma ferramenta
    o código Python executa a função correspondente
    o resultado é devolvido a Claude
    Claude responde ou pede outra ferramenta
```

## Rodando

```bash
cp .env.example .env   # edite e coloque sua ANTHROPIC_API_KEY
python agent.py
```

## Experimente

```
Você: quanto é 15 vezes 23?
  [ferramenta] calculadora({'expressao': '15 * 23'})
  [resultado] 345
Claude: 15 vezes 23 é 345.

Você: que dia e hora são agora?
  [ferramenta] hora_atual({})
  [resultado] 2026-08-05 14:32:10
Claude: Agora são 05/08/2026, 14:32.
```

## O que observar no código

- `TOOLS`: cada ferramenta é descrita com nome, descrição (que o Claude usa para decidir quando chamar) e um schema JSON dos parâmetros.
- `response.stop_reason == "tool_use"` é o sinal de que o Claude quer chamar uma ferramenta antes de responder.
- O resultado da ferramenta volta como uma mensagem de `tool_result`, identificada pelo `tool_use_id` — é assim que o Claude sabe a qual chamada aquele resultado pertence.
