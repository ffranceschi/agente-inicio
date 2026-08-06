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
        max_tokens=4096,
        messages=messages,
    )

    assistant_text = "".join(
        block.text for block in response.content if block.type == "text"
    ) or "(sem texto na resposta)"
    print(f"Claude: {assistant_text}\n")

    messages.append({"role": "assistant", "content": response.content})
