# Assistente Jarvis

Assistente de voz em Python que escuta comandos em português pelo microfone e responde falando.

## O que ele faz

- Cumprimenta de acordo com o horário (bom dia, boa tarde ou boa noite)
- Diz as horas quando você pergunta "que horas são"
- Pesquisa na Wikipédia em português e lê um resumo do resultado
- Abre o YouTube e o Google por comando de voz
- Encerra ao ouvir "desligar" ou "fechar sistema"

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
