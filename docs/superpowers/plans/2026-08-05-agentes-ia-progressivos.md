# Projetos progressivos de aprendizado de agentes de IA — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Criar 3 subprojetos Python independentes e progressivos (chat com memória → agent loop com tool use → ReAct) que ensinam, na prática, os conceitos fundamentais de agentes de IA usando a API do Claude, rodando 100% localmente.

**Architecture:** Repositório com 3 pastas autocontidas (`01-chat-com-memoria/`, `02-agent-tool-use/`, `03-react-agent/`), cada uma com um único script `.py`, um `README.md` explicando o conceito daquele estágio e um `.env.example`. Um `requirements.txt` e `venv` compartilhados na raiz. Sem framework de agentes — cada script implementa seu próprio loop manualmente, para fins didáticos.

**Tech Stack:** Python 3.10+, SDK oficial `anthropic`, `python-dotenv` para carregar a chave de API de um `.env` local. Modelo: `claude-sonnet-5`.

## Global Constraints

- Modelo fixo: `claude-sonnet-5` (constante `MODEL` no topo de cada script).
- Chave de API lida de `ANTHROPIC_API_KEY` via `python-dotenv`, nunca hardcoded.
- Sem testes automatizados — verificação é manual, rodando cada script no terminal (decisão da spec).
- Sem frameworks de agente (LangChain, etc.) — só o SDK `anthropic` puro, para expor o mecanismo.
- Todo texto de UI/README em português, consistente com o pedido do usuário.

---

### Task 1: Scaffolding do repositório

**Files:**
- Create: `.gitignore`
- Create: `requirements.txt`
- Create: `README.md`

**Interfaces:**
- Produces: ambiente virtual `venv/` na raiz do repo, com `anthropic` e `python-dotenv` instalados — todas as tasks seguintes dependem disso para rodar seus scripts.

- [ ] **Step 1: Criar `.gitignore`**

```
venv/
__pycache__/
*.pyc
.env
```

- [ ] **Step 2: Criar `requirements.txt`**

```
anthropic>=0.40.0
python-dotenv>=1.0.0
```

- [ ] **Step 3: Criar `README.md` na raiz**

```markdown
# Aprendendo Agentes de IA com Claude

Três projetos progressivos para entender os conceitos fundamentais de agentes de IA, usando Python puro e a API do Claude (Anthropic). Cada pasta é independente e evolui a partir da anterior.

## Ordem de estudo

1. **[01-chat-com-memoria](01-chat-com-memoria/)** — como o contexto é passado ao modelo entre turnos de conversa.
2. **[02-agent-tool-use](02-agent-tool-use/)** — como o Claude decide chamar ferramentas (funções Python) e como funciona o loop de decisão → ação → observação → resposta.
3. **[03-react-agent](03-react-agent/)** — raciocínio explícito intercalado com ação, combinando ferramentas em múltiplos passos.

## Setup (uma vez, para todos os projetos)

\`\`\`bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
\`\`\`

## Chave de API

Cada subprojeto lê a chave de um arquivo `.env` próprio. Copie o `.env.example` de dentro de cada pasta para `.env` e coloque sua chave da Anthropic (`ANTHROPIC_API_KEY`).

Para conseguir uma chave: [console.anthropic.com](https://console.anthropic.com/).

## Rodando cada projeto

\`\`\`bash
cd 01-chat-com-memoria
cp .env.example .env   # edite e coloque sua chave
python chat.py
\`\`\`

Repita para `02-agent-tool-use` e `03-react-agent`.
```

- [ ] **Step 4: Criar e ativar o venv, instalar dependências**

Run:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
Expected: instalação concluída sem erros; `pip show anthropic` e `pip show python-dotenv` mostram as versões instaladas.

- [ ] **Step 5: Commit**

```bash
git add .gitignore requirements.txt README.md
git commit -m "Add repo scaffolding: gitignore, shared requirements, root README"
```

---

### Task 2: Estágio 1 — Chat com memória

**Files:**
- Create: `01-chat-com-memoria/chat.py`
- Create: `01-chat-com-memoria/README.md`
- Create: `01-chat-com-memoria/.env.example`

**Interfaces:**
- Consumes: `venv` e dependências da Task 1.
- Produces: nenhum símbolo compartilhado com outras tasks — script autocontido.

- [ ] **Step 1: Criar `.env.example`**

```
ANTHROPIC_API_KEY=sk-ant-sua-chave-aqui
```

- [ ] **Step 2: Criar `chat.py`**

```python
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-sonnet-5"

api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise SystemExit(
        "ANTHROPIC_API_KEY não encontrada.\n"
        "Copie 01-chat-com-memoria/.env.example para .env e coloque sua chave."
    )

client = Anthropic(api_key=api_key)

messages = []

print("Chat com memória — digite 'sair' para encerrar.\n")

while True:
    user_input = input("Você: ").strip()
    if user_input.lower() in ("sair", "exit", "quit"):
        break
    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=messages,
    )

    assistant_text = "".join(
        block.text for block in response.content if block.type == "text"
    )
    print(f"Claude: {assistant_text}\n")

    messages.append({"role": "assistant", "content": response.content})
```

- [ ] **Step 3: Criar `README.md`**

```markdown
# 1. Chat com memória

## Conceito

A API do Claude é *stateless* — cada chamada é independente e não guarda nada do passado. "Memória" numa conversa é, na prática, reenviar o histórico completo de mensagens a cada nova chamada.

Este exemplo mantém uma lista `messages` em memória do processo Python e a reenvia por completo a cada turno.

## Rodando

\`\`\`bash
cp .env.example .env   # edite e coloque sua ANTHROPIC_API_KEY
python chat.py
\`\`\`

## Experimente

\`\`\`
Você: meu nome é Ana
Claude: ...
Você: qual é o meu nome?
Claude: Seu nome é Ana.
\`\`\`

Se você comentar a última linha do loop (a que adiciona a resposta em `messages`), o Claude vai "esquecer" o nome no turno seguinte — é uma boa forma de ver a memória "quebrando" na prática.

## O que observar no código

- `messages` começa vazia e cresce a cada turno (usuário e assistente).
- Cada chamada a `client.messages.create` reenvia a lista inteira — quanto mais longa a conversa, mais tokens (e custo) por chamada.
```

- [ ] **Step 4: Verificação manual**

Run:
```bash
cd 01-chat-com-memoria
cp .env.example .env
# edite .env e coloque sua chave real da Anthropic
python chat.py
```
No prompt, digite `meu nome é Ana`, depois `qual é o meu nome?`.
Expected: a segunda resposta menciona "Ana" — confirma que o histórico está sendo reenviado corretamente. Digite `sair` para encerrar.

- [ ] **Step 5: Commit**

```bash
cd ..
git add 01-chat-com-memoria/
git commit -m "Add stage 1: chat with memory example"
```

---

### Task 3: Estágio 2 — Agent loop com tool use

**Files:**
- Create: `02-agent-tool-use/agent.py`
- Create: `02-agent-tool-use/README.md`
- Create: `02-agent-tool-use/.env.example`

**Interfaces:**
- Consumes: `venv` e dependências da Task 1.
- Produces: nenhum símbolo compartilhado com outras tasks — script autocontido (o estágio 3 duplica a lógica de ferramentas propositalmente, para se manter autossuficiente).

- [ ] **Step 1: Criar `.env.example`**

```
ANTHROPIC_API_KEY=sk-ant-sua-chave-aqui
```

- [ ] **Step 2: Criar `agent.py`**

```python
import datetime
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-sonnet-5"

api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise SystemExit(
        "ANTHROPIC_API_KEY não encontrada.\n"
        "Copie 02-agent-tool-use/.env.example para .env e coloque sua chave."
    )

client = Anthropic(api_key=api_key)

TOOLS = [
    {
        "name": "calculadora",
        "description": (
            "Avalia uma expressão matemática simples, com +, -, *, / e "
            "parênteses. Use sempre que precisar fazer uma conta."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "expressao": {
                    "type": "string",
                    "description": "Expressão matemática a avaliar, ex: '2 + 3 * 4'",
                }
            },
            "required": ["expressao"],
        },
    },
    {
        "name": "hora_atual",
        "description": (
            "Retorna a data e hora atuais do sistema. Use quando precisar "
            "saber o dia, mês, ano ou horário de agora."
        ),
        "input_schema": {
            "type": "object",
            "properties": {},
        },
    },
]


def calculadora(expressao: str) -> str:
    caracteres_permitidos = set("0123456789+-*/(). ")
    if not set(expressao) <= caracteres_permitidos:
        return f"Erro: expressão contém caracteres não permitidos: {expressao!r}"
    try:
        resultado = eval(expressao, {"__builtins__": {}}, {})
    except Exception as exc:
        return f"Erro ao avaliar '{expressao}': {exc}"
    return str(resultado)


def hora_atual() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def executar_ferramenta(nome: str, entrada: dict) -> str:
    if nome == "calculadora":
        return calculadora(entrada["expressao"])
    if nome == "hora_atual":
        return hora_atual()
    return f"Erro: ferramenta desconhecida '{nome}'"


def rodar_agente(pergunta: str) -> str:
    messages = [{"role": "user", "content": pergunta}]

    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            tools=TOOLS,
            messages=messages,
        )

        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            return "".join(
                block.text for block in response.content if block.type == "text"
            )

        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"  [ferramenta] {block.name}({block.input})")
                resultado = executar_ferramenta(block.name, block.input)
                print(f"  [resultado] {resultado}")
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": resultado,
                    }
                )

        messages.append({"role": "user", "content": tool_results})


if __name__ == "__main__":
    print("Agente com ferramentas — digite 'sair' para encerrar.\n")
    while True:
        pergunta = input("Você: ").strip()
        if pergunta.lower() in ("sair", "exit", "quit"):
            break
        if not pergunta:
            continue
        resposta = rodar_agente(pergunta)
        print(f"Claude: {resposta}\n")
```

- [ ] **Step 3: Criar `README.md`**

```markdown
# 2. Agent loop com tool use

## Conceito

Um "agente" de IA, no sentido mais básico, é um modelo que pode pedir para executar ações (ferramentas) e usar o resultado dessas ações para continuar a resposta. O Claude não executa nada sozinho — ele *pede* para você (o código) executar, e você devolve o resultado.

Este exemplo define duas ferramentas simples:
- `calculadora`: avalia expressões matemáticas.
- `hora_atual`: retorna a data/hora do sistema.

E implementa o loop manual do agente, para deixar visível cada etapa:

\`\`\`
enquanto a resposta pedir uma ferramenta:
    Claude decide chamar uma ferramenta
    o código Python executa a função correspondente
    o resultado é devolvido a Claude
    Claude responde ou pede outra ferramenta
\`\`\`

## Rodando

\`\`\`bash
cp .env.example .env   # edite e coloque sua ANTHROPIC_API_KEY
python agent.py
\`\`\`

## Experimente

\`\`\`
Você: quanto é 15 vezes 23?
  [ferramenta] calculadora({'expressao': '15 * 23'})
  [resultado] 345
Claude: 15 vezes 23 é 345.

Você: que dia e hora são agora?
  [ferramenta] hora_atual({})
  [resultado] 2026-08-05 14:32:10
Claude: Agora são 05/08/2026, 14:32.
\`\`\`

## O que observar no código

- `TOOLS`: cada ferramenta é descrita com nome, descrição (que o Claude usa para decidir quando chamar) e um schema JSON dos parâmetros.
- `response.stop_reason == "tool_use"` é o sinal de que o Claude quer chamar uma ferramenta antes de responder.
- O resultado da ferramenta volta como uma mensagem de `tool_result`, identificada pelo `tool_use_id` — é assim que o Claude sabe a qual chamada aquele resultado pertence.
```

- [ ] **Step 4: Verificação manual**

Run:
```bash
cd 02-agent-tool-use
cp .env.example .env
# edite .env e coloque sua chave real da Anthropic
python agent.py
```
No prompt, digite `quanto é 15 vezes 23?`.
Expected: o terminal mostra `[ferramenta] calculadora(...)` e `[resultado] 345`, seguido de uma resposta do Claude mencionando 345. Digite `que dia e hora são agora?` e confirme que a ferramenta `hora_atual` é chamada. Digite `sair` para encerrar.

- [ ] **Step 5: Commit**

```bash
cd ..
git add 02-agent-tool-use/
git commit -m "Add stage 2: tool-use agent loop example"
```

---

### Task 4: Estágio 3 — Agente ReAct

**Files:**
- Create: `03-react-agent/react_agent.py`
- Create: `03-react-agent/README.md`
- Create: `03-react-agent/.env.example`

**Interfaces:**
- Consumes: `venv` e dependências da Task 1.
- Produces: nenhum símbolo compartilhado com outras tasks — script autocontido.

- [ ] **Step 1: Criar `.env.example`**

```
ANTHROPIC_API_KEY=sk-ant-sua-chave-aqui
```

- [ ] **Step 2: Criar `react_agent.py`**

```python
import datetime
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-sonnet-5"

api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise SystemExit(
        "ANTHROPIC_API_KEY não encontrada.\n"
        "Copie 03-react-agent/.env.example para .env e coloque sua chave."
    )

client = Anthropic(api_key=api_key)

TOOLS = [
    {
        "name": "calculadora",
        "description": (
            "Avalia uma expressão matemática simples, com +, -, *, / e "
            "parênteses. Use sempre que precisar fazer uma conta."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "expressao": {
                    "type": "string",
                    "description": "Expressão matemática a avaliar, ex: '2 + 3 * 4'",
                }
            },
            "required": ["expressao"],
        },
    },
    {
        "name": "hora_atual",
        "description": (
            "Retorna a data e hora atuais do sistema. Use quando precisar "
            "saber o dia, mês, ano ou horário de agora."
        ),
        "input_schema": {
            "type": "object",
            "properties": {},
        },
    },
]


def calculadora(expressao: str) -> str:
    caracteres_permitidos = set("0123456789+-*/(). ")
    if not set(expressao) <= caracteres_permitidos:
        return f"Erro: expressão contém caracteres não permitidos: {expressao!r}"
    try:
        resultado = eval(expressao, {"__builtins__": {}}, {})
    except Exception as exc:
        return f"Erro ao avaliar '{expressao}': {exc}"
    return str(resultado)


def hora_atual() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def executar_ferramenta(nome: str, entrada: dict) -> str:
    if nome == "calculadora":
        return calculadora(entrada["expressao"])
    if nome == "hora_atual":
        return hora_atual()
    return f"Erro: ferramenta desconhecida '{nome}'"


def rodar_agente_react(pergunta: str) -> str:
    messages = [{"role": "user", "content": pergunta}]

    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=2048,
            thinking={"type": "adaptive", "display": "summarized"},
            tools=TOOLS,
            messages=messages,
        )

        messages.append({"role": "assistant", "content": response.content})

        for block in response.content:
            if block.type == "thinking" and block.thinking:
                print(f"  [pensando] {block.thinking}\n")

        if response.stop_reason != "tool_use":
            return "".join(
                block.text for block in response.content if block.type == "text"
            )

        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"  [ação] {block.name}({block.input})")
                resultado = executar_ferramenta(block.name, block.input)
                print(f"  [observação] {resultado}\n")
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": resultado,
                    }
                )

        messages.append({"role": "user", "content": tool_results})


if __name__ == "__main__":
    print("Agente ReAct — digite 'sair' para encerrar.")
    print(
        "Experimente: 'quantos dias faltam para o fim do ano, multiplicado por 3?'\n"
    )
    while True:
        pergunta = input("Você: ").strip()
        if pergunta.lower() in ("sair", "exit", "quit"):
            break
        if not pergunta:
            continue
        resposta = rodar_agente_react(pergunta)
        print(f"Claude: {resposta}\n")
```

- [ ] **Step 3: Criar `README.md`**

```markdown
# 3. Agente ReAct (raciocínio + ação)

## Conceito

ReAct é um padrão onde o modelo intercala **raciocínio explícito** (pensar sobre o problema) com **ações** (chamar ferramentas) e **observações** (o resultado dessas ações), repetindo esse ciclo até chegar numa resposta final.

Este exemplo reaproveita as mesmas ferramentas do estágio 2 (`calculadora`, `hora_atual`), mas ativa o *thinking* do Claude e imprime cada bloco de raciocínio no terminal antes de cada ação — para deixar visível o ciclo Reason → Act → Observe.

## Rodando

\`\`\`bash
cp .env.example .env   # edite e coloque sua ANTHROPIC_API_KEY
python react_agent.py
\`\`\`

## Experimente

\`\`\`
Você: quantos dias faltam para o fim do ano, multiplicado por 3?
  [pensando] Preciso saber a data de hoje primeiro, depois calcular os dias até 31/12...
  [ação] hora_atual({})
  [observação] 2026-08-05 14:32:10

  [pensando] Hoje é 5 de agosto de 2026. Faltam N dias até 31/12. Agora multiplico por 3...
  [ação] calculadora({'expressao': 'N * 3'})
  [observação] ...
Claude: Faltam ... dias, multiplicado por 3 dá ...
\`\`\`

(Os valores exatos variam conforme a data em que você rodar.)

## O que observar no código

- `thinking={"type": "adaptive", "display": "summarized"}` liga o raciocínio do modelo e pede um resumo legível dele.
- Cada resposta pode conter um bloco `thinking` (o raciocínio) e depois um ou mais blocos `tool_use` (as ações) — o código percorre `response.content` tratando cada tipo.
- Compare com o `agent.py` do estágio 2: a estrutura do loop é quase idêntica — a diferença é só a linha de `thinking` e o print do raciocínio.
```

- [ ] **Step 4: Verificação manual**

Run:
```bash
cd 03-react-agent
cp .env.example .env
# edite .env e coloque sua chave real da Anthropic
python react_agent.py
```
No prompt, digite `quantos dias faltam para o fim do ano, multiplicado por 3?`.
Expected: o terminal mostra ao menos um bloco `[pensando]`, depois `[ação] hora_atual(...)` e `[observação] ...`, seguido de outro ciclo pensando → `[ação] calculadora(...)` → `[observação] ...`, e por fim uma resposta final do Claude combinando os dois resultados. Digite `sair` para encerrar.

- [ ] **Step 5: Commit**

```bash
cd ..
git add 03-react-agent/
git commit -m "Add stage 3: ReAct agent example"
```

---

## Self-Review Notes

- **Spec coverage:** todos os itens da spec (`01-chat-com-memoria`, `02-agent-tool-use`, `03-react-agent`, README raiz, `.gitignore`, `requirements.txt`, modelo `claude-sonnet-5`, `.env` por pasta, sem testes automatizados, tratamento de erro visível para chave ausente) estão cobertos pelas Tasks 1–4.
- **Placeholder scan:** nenhum "TBD"/"implementar depois" — todo código e README estão completos e prontos para uso.
- **Type/interface consistency:** as três ferramentas (`calculadora`, `hora_atual`) têm assinatura idêntica nos estágios 2 e 3 (duplicação proposital, documentada nas Interfaces de cada task, para manter cada pasta autocontida).
