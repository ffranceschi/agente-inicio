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

Se você comentar a última linha do loop (a que adiciona a resposta em `messages`), o Claude vai "esquecer" o nome no turno seguinte — é uma boa forma de ver a memória "quebrando" na prática.

## O que observar no código

- `messages` começa vazia e cresce a cada turno (usuário e assistente).
- Cada chamada a `client.messages.create` reenvia a lista inteira — quanto mais longa a conversa, mais tokens (e custo) por chamada.
