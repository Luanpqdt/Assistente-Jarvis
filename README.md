# Assistente Jarvis

Assistente de voz em Python que escuta comandos em português pelo microfone e responde falando.

A versão atual evoluiu o projeto original com ideias inspiradas no [OpenUltron](https://github.com/codeWithNitish01/OpenUltron) — palavra de ativação, comandos instantâneos sem IA e confirmação antes de encerrar — mantendo o código próprio, simples e em português.

## Como funciona

Diga **"Jarvis"** seguido do comando, por exemplo: *"Jarvis, que horas são?"*.
Conversas sem a palavra de ativação são ignoradas.

## O que ele faz

- Cumprimenta de acordo com o horário (bom dia, boa tarde ou boa noite)
- Diz as horas e a data de hoje
- Pesquisa na Wikipédia em português e lê um resumo do resultado
- Pesquisa qualquer termo no Google
- Abre YouTube, Google, Gmail, GitHub e WhatsApp Web por comando de voz
- Lista os próprios comandos ao ouvir "ajuda"
- Pede confirmação por voz antes de desligar

## Tecnologias

- Python
- SpeechRecognition (reconhecimento de voz, usando o serviço do Google)
- pyttsx3 (síntese de voz)
- wikipedia (busca na Wikipédia)

## Como executar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Execute o assistente:

```bash
python jarvis.py
```

É necessário um microfone funcionando e conexão com a internet para o reconhecimento de voz e para a busca na Wikipédia.

## Autor

Projeto de portfólio de Luan Dimas, estudante de Ciência de Dados.
