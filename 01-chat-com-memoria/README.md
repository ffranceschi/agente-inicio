# 1. Chat com memória

## Conceito

A API do Claude é *stateless* — cada chamada é independente e não guarda nada do passado. "Memória" numa conversa é, na prática, reenviar o histórico completo de mensagens a cada nova chamada.

Este exemplo mantém uma lista `messages` em memória do processo Python e a reenvia por completo a cada turno.

## Rodando

```bash
cp .env.example .env   # edite e coloque sua ANTHROPIC_API_KEY
python chat.py
```

## Experimente

```
Você: meu nome é Ana
Claude: ...
Você: qual é o meu nome?
Claude: Seu nome é Ana.
```

Comentar a última linha do loop (a que adiciona a resposta em `messages`) não é suficiente para "quebrar" a memória: cada turno do usuário continua se acumulando em `messages`, e a API funde mensagens consecutivas do mesmo papel em um único turno — então "Ana" continua no contexto e o Claude ainda responde certo.

Para ver a memória quebrar de verdade, altere temporariamente a chamada `client.messages.create(...)` para enviar só o turno atual em vez do histórico completo — troque `messages=messages` por `messages=[{"role": "user", "content": user_input}]` dentro do loop. Agora nada do histórico é reenviado, e no turno seguinte o Claude genuinamente esqueceu "Ana". Depois de testar, desfaça a mudança (volte para `messages=messages`) para restaurar a memória.

## O que observar no código

- `messages` começa vazia e cresce a cada turno (usuário e assistente).
- Cada chamada a `client.messages.create` reenvia a lista inteira — quanto mais longa a conversa, mais tokens (e custo) por chamada.
