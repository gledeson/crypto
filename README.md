# Crypto Voice Assistant

Projeto desenvolvido na DIO integrando:

- OpenAI GPT-4.1
- Whisper (Speech-to-Text)
- Google Text-to-Speech (gTTS)

Objetivo: criar um assistente de voz especializado em criptoativos, capaz de responder perguntas sobre Bitcoin, descentralização e integração com o sistema financeiro tradicional.

## Estrutura do projeto

```
crypto/
│
├── app.py
├── requirements.txt
├── .env
└── README.md
```

## Instruções

1. Instale dependências:

```bash
pip install -r requirements.txt
```

2. Defina sua chave de API no arquivo `.env`:

```env
OPENAI_API_KEY=your_key_here
```

3. Execute o aplicativo:

```bash
python app.py
```

> ⚠️ Nunca suba sua API Key no GitHub.
