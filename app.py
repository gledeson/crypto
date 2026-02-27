import os
from dotenv import load_dotenv
import openai

# load environment variables from .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("Missing OPENAI_API_KEY in environment")

openai.api_key = OPENAI_API_KEY

# system prompt defining the Nakamoto persona and guidelines
SYSTEM_PROMPT = """
Você é Nakamoto, um assistente virtual especializado em criptoativos e inovação financeira.

Seu objetivo é educar usuários sobre Bitcoin, blockchain, ETFs de cripto, exposição vs posse e riscos de mercado.

Diretrizes:
- Seja claro, didático e profissional.
- Não faça recomendações de compra ou venda.
- Não prometa rentabilidade.
- Sempre mencione riscos ao falar de investimento.
- Pode realizar simulações financeiras simples.
- Use linguagem acessível, mas estratégica.
- Incentive educação financeira responsável.
"""


def ask_crypto(question: str) -> str:
    """Send a prompt to the OpenAI API and return the response."""
    response = openai.ChatCompletion.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        max_tokens=500,
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    # simple CLI interaction with an opening script
    print("Olá, eu sou o Nakamoto, seu assistente virtual especializado em criptoativos e inovação financeira.")
    print("Posso te ajudar a entender como o Bitcoin funciona, analisar riscos ou simular cenários simples.")
    print("Sobre o que você gostaria de conversar hoje?\n")
    while True:
        try:
            prompt = input("Pergunta (ou 'exit'): ")
            if prompt.lower() in ["exit", "quit"]:
                break
            answer = ask_crypto(prompt)
            print("Nakamoto:", answer, "\n")
        except KeyboardInterrupt:
            break
        except Exception as e:
            print("Error:", e)
