# Aprendendo Agentes de IA com Claude

Três projetos progressivos para entender os conceitos fundamentais de agentes de IA, usando Python puro e a API do Claude (Anthropic). Cada pasta é independente e evolui a partir da anterior.

## Ordem de estudo

1. **[01-chat-com-memoria](01-chat-com-memoria/)** — como o contexto é passado ao modelo entre turnos de conversa.
2. **[02-agent-tool-use](02-agent-tool-use/)** — como o Claude decide chamar ferramentas (funções Python) e como funciona o loop de decisão → ação → observação → resposta.
3. **[03-react-agent](03-react-agent/)** — raciocínio explícito intercalado com ação, combinando ferramentas em múltiplos passos.

## Setup (uma vez, para todos os projetos)

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
```

## Chave de API

Cada subprojeto lê a chave de um arquivo `.env` próprio. Copie o `.env.example` de dentro de cada pasta para `.env` e coloque sua chave da Anthropic (`ANTHROPIC_API_KEY`).

Para conseguir uma chave: [console.anthropic.com](https://console.anthropic.com/).

## Rodando cada projeto

```bash
cd 01-chat-com-memoria
cp .env.example .env   # edite e coloque sua chave
python chat.py
```

Repita para `02-agent-tool-use` e `03-react-agent`.
