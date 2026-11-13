import datetime
import os
import webbrowser
import pyttsx3
import speech_recognition as sr
import wikipedia
import asyncio


# Configuração da voz do Jarvis
engine = pyttsx3.init()
voices = engine.getProperty("voices")
# Tenta definir uma voz em português (se disponível)
for voice in voices:
  if "portuguese" in voice.languages or "pt" in voice.id.lower():
    engine.setProperty("voice", voice.id)
    break
  print(f"ID: {voice.id} - Nome: {voice.nome}")
engine.setProperty('voice', voice.id)
engine.setProperty("rate", 180)  # Velocidade da fala 
engine.say("Olá! Eu sou o Jarvis atualizado")
engine.runAndWait()


def falar(texto):
  """Faz o computador falar o texto fornecido"""
  print(f"Jarvis: {texto}")
  engine.say(texto)
  engine.runAndWait()


def ouvir_microfone():
  """Captura áudio do microfone e converte em texto"""
  r = sr.Recognizer()
  with sr.Microphone() as source:
    print("Ouvindo...")
    r.adjust_for_ambient_noise(source, duration=1)
    audio = r.listen(source)

  try:
    print("Reconhecendo...")
    comando = r.recognize_google(audio, language="pt-BR")
    print(f"Você disse: {comando}")
    return comando.lower()
  except sr.UnknownValueError:
    falar("Não foi nada, Maluco")
    return ""
  except sr.RequestError:
    falar("Erro de conexão com o serviço de reconhecimento de voz.")
    return ""


def saudacao():
  """Cumprimenta o usuário com base no horário"""
  hora = datetime.datetime.now().hour
  if 0 <= hora < 12:
    falar("Bom dia!")
  elif 12 <= hora < 18:
    falar("Boa tarde!")
  else:
    falar("Boa noite!")
  falar("Sou o seu Jarvis. Como posso ajudar?")


def executar_jarvis():
  saudacao()
  while True:
    comando = ouvir_microfone()

    if not comando:
      continue

    # 1. Horas
    if "que horas são" in comando:
      hora_atual = datetime.datetime.now().strftime("%H:%M")
      falar(f"Agora são {hora_atual}")

    # 2. Pesquisar na Wikipedia
    elif "wikipedia" in comando or "pesquisar sobre" in comando:
      falar("Pesquisando...")
      pesquisa = (
          comando.replace("wikipedia", "").replace("pesquisar sobre", "").strip()
      )
      wikipedia.set_lang("pt")
      try:
        resultado = wikipedia.summary(pesquisa, sentences=2)
        falar("De acordo com a Wikipédia:")
        falar(resultado)
      except Exception:
        falar("Não encontrei nada sobre isso.")

    # 3. Abrir o Google ou navegar na web
    elif "abrir youtube" in comando:
      falar("Abrindo o YouTube")
      webbrowser.open("https://www.youtube.com")

    elif "abrir google" in comando:
      falar("Abrindo o Google")
      webbrowser.open("https://www.google.com")

    # 4. Desligar o assistente
    elif "desligar" in comando or "fechar sistema" in comando:
      falar("Até logo! Desligando os sistemas.")
      break


if __name__ == "__main__":
  executar_jarvis()

  

