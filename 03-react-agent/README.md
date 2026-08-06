# 3. Agente ReAct (raciocínio + ação)

## Conceito

ReAct é um padrão onde o modelo intercala **raciocínio explícito** (pensar sobre o problema) com **ações** (chamar ferramentas) e **observações** (o resultado dessas ações), repetindo esse ciclo até chegar numa resposta final.

Este exemplo reaproveita as mesmas ferramentas do estágio 2 (`calculadora`, `hora_atual`), mas ativa o *thinking* do Claude e imprime cada bloco de raciocínio no terminal antes de cada ação — para deixar visível o ciclo Reason → Act → Observe.

## Rodando

```bash
cp .env.example .env   # edite e coloque sua ANTHROPIC_API_KEY
python react_agent.py
```

## Experimente

```
Você: quantos dias faltam para o fim do ano, multiplicado por 3?
  [pensando] Preciso saber a data de hoje primeiro, depois calcular os dias até 31/12...
  [ação] hora_atual({})
  [observação] 2026-08-05 14:32:10

  [pensando] Hoje é 5 de agosto de 2026. Faltam N dias até 31/12. Agora multiplico por 3...
  [ação] calculadora({'expressao': 'N * 3'})
  [observação] ...
Claude: Faltam ... dias, multiplicado por 3 dá ...
```

(Os valores exatos variam conforme a data em que você rodar.)

## O que observar no código

- `thinking={"type": "adaptive", "display": "summarized"}` liga o raciocínio do modelo e pede um resumo legível dele.
- Cada resposta pode conter um bloco `thinking` (o raciocínio) e depois um ou mais blocos `tool_use` (as ações) — o código percorre `response.content` tratando cada tipo.
- Compare com o `agent.py` do estágio 2: a estrutura do loop é quase idêntica — a diferença é só a linha de `thinking` e o print do raciocínio.
