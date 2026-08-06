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
    if len(expressao) > 100:
        return "Erro: expressão muito longa."
    caracteres_permitidos = set("0123456789+-*/(). ")
    if not set(expressao) <= caracteres_permitidos:
        return f"Erro: expressão contém caracteres não permitidos: {expressao!r}"
    try:
        # eval() aqui é seguro o bastante para um exemplo local e didático (o
        # allowlist de caracteres bloqueia qualquer coisa que não seja número
        # ou operador), mas nunca use eval() com entrada de terceiros em produção.
        resultado = eval(expressao, {"__builtins__": {}}, {})
    except Exception as exc:
        return f"Erro ao avaliar '{expressao}': {exc}"
    return str(resultado)


def hora_atual() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def executar_ferramenta(nome: str, entrada: dict) -> str:
    if nome == "calculadora":
        return calculadora(entrada.get("expressao", ""))
    if nome == "hora_atual":
        return hora_atual()
    return f"Erro: ferramenta desconhecida '{nome}'"


def rodar_agente_react(pergunta: str) -> str:
    messages = [{"role": "user", "content": pergunta}]

    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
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
            ) or "(sem texto na resposta)"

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
