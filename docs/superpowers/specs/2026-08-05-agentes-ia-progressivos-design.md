# Design: Projetos progressivos de aprendizado de agentes de IA com Claude

## Contexto e objetivo

O usuário está aprendendo os conceitos fundamentais de agentes de IA e quer um
conjunto de projetos de exemplo simples, bem explicados, usando Python puro e
a API do Claude (Anthropic), rodando 100% localmente. A ideia é evoluir
gradualmente: começar do conceito mais simples e ir aumentando a
complexidade, entendendo cada mecanismo antes de passar para o próximo.

## Escopo

Três subprojetos independentes no mesmo repositório, ordenados do mais
simples ao mais complexo:

1. **Chat com memória** — como o contexto é passado ao modelo entre turnos.
2. **Agent loop com tool use** — como o Claude decide chamar ferramentas
   (funções Python) e como o desenvolvedor implementa o loop de
   decisão → ação → observação → resposta.
3. **ReAct (raciocínio + ação em passos)** — loop onde o racicínio do modelo
   fica visível entre cada ação, usando perguntas que exigem múltiplos
   passos combinando as ferramentas do estágio anterior.

## Arquitetura

```
agente-inicio/
├── README.md                     (visão geral e ordem de estudo)
├── .gitignore                    (.env, venv/, __pycache__/)
├── requirements.txt              (dependências compartilhadas: anthropic, python-dotenv)
├── 01-chat-com-memoria/
│   ├── chat.py
│   ├── README.md
│   └── .env.example
├── 02-agent-tool-use/
│   ├── agent.py
│   ├── README.md
│   └── .env.example
└── 03-react-agent/
    ├── react_agent.py
    ├── README.md
    └── .env.example
```

Cada subprojeto é autocontido em termos de código e explicação (seu próprio
README explicando o conceito específico daquele estágio), mas compartilha um
único ambiente virtual (`venv`) e `requirements.txt` na raiz do repo, para
evitar reinstalar dependências três vezes.

## Componentes

### 1. `01-chat-com-memoria/chat.py`

Loop de terminal simples que mantém uma lista `messages = []` em memória do
processo. A cada turno:
- adiciona `{"role": "user", "content": <input do usuário>}`
- chama `client.messages.create(...)` reenviando o histórico completo
- adiciona a resposta do assistente à lista
- imprime a resposta

Objetivo didático: deixar claro que a API é *stateless* — "memória" é
simplesmente reenviar o histórico completo a cada chamada.

### 2. `02-agent-tool-use/agent.py`

Define duas ferramentas como funções Python puras:
- `calculadora(expressao: str) -> str`: avalia uma expressão aritmética simples.
- `hora_atual() -> str`: retorna a data/hora atual do sistema.

Implementa o **loop manual** do agente (não o Tool Runner do SDK, que
esconde o mecanismo):

```
enquanto stop_reason == "tool_use":
    Claude decide chamar uma ferramenta
    o código Python executa a função correspondente
    o resultado é devolvido a Claude como tool_result
    Claude responde ou chama outra ferramenta
```

Escolha deliberada: o loop manual é mais verboso que o Tool Runner, mas torna
visível cada etapa do mecanismo — que é o ponto de aprendizado desse estágio.

### 3. `03-react-agent/react_agent.py`

Reaproveita as mesmas duas ferramentas do estágio 2, mas com perguntas de
exemplo que exigem **combinar** as duas em múltiplos passos (ex: "quantos
dias faltam para o fim do ano, multiplicado por 3?"). Usa os blocos de
`thinking` retornados pela API (thinking adaptativo, com
`display: "summarized"`) para imprimir no terminal o raciocínio do Claude
antes de cada ação, tornando visível o padrão Reason → Act → Observe.

## Configuração e execução

- **Modelo**: `claude-sonnet-5`, fixo como constante no topo de cada script
  (fácil de trocar depois).
- **Dependências**: `anthropic` (SDK oficial) + `python-dotenv`. Um único
  `venv` na raiz do repositório serve para os três subprojetos.
- **Chave de API**: cada subprojeto lê `ANTHROPIC_API_KEY` de um arquivo
  `.env` local via `python-dotenv`. Cada pasta tem um `.env.example` de
  referência; o `.env` real fica fora do git via `.gitignore` na raiz.

## Tratamento de erros

Tratamento simples e visível, não escondido atrás de `try/except` genérico:
- Se `ANTHROPIC_API_KEY` não estiver configurada, mensagem clara orientando
  a criar o `.env` a partir do `.env.example`.
- Erros da API (rate limit, autenticação, etc.) propagam com contexto
  mínimo adicionado — o objetivo é que o usuário aprenda a ler os erros
  reais da SDK, não que sejam mascarados.

## Testes

Nenhum teste automatizado. É um projeto de aprendizado executado
interativamente no terminal. Cada README traz exemplos de perguntas para
digitar e o comportamento esperado, servindo como roteiro manual de
verificação.
