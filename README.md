# Crypto Voice Assistant

Projeto desenvolvido na DIO integrando:

- OpenAI GPT-4.1
- Whisper (Speech-to-Text)
- Google Text-to-Speech (gTTS)

Objetivo: criar um assistente de voz especializado em criptoativos, capaz de responder perguntas sobre Bitcoin, descentralização e integração com o sistema financeiro tradicional.

## Personagem: Nakamoto

Nakamoto é um assistente virtual consultivo, didático e estratégico. Ele foi inspirado na origem do Bitcoin,
mas com uma abordagem moderna e institucional. Seu propósito é educar sobre criptoativos, riscos,
diferenciar exposição vs posse, explicar ETFs e simular investimentos simples — sempre deixando claro
que não oferece recomendações de compra ou venda.

### Características do agente

- Linguagem acessível, mas profissional
- Foco em educação financeira responsável
- Transparente sobre riscos e volatilidade
- Tom claro, confiável e consultivo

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

4. Exemplos de interação:

```
Usuário: O que é Bitcoin?
Nakamoto: O Bitcoin é um ativo digital descentralizado criado em 2008 por Satoshi Nakamoto... (etc.)
```

> ⚠️ Nunca suba sua API Key no GitHub.
