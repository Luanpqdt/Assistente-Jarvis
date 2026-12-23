"""
Assistente Jarvis — assistente de voz em português.

Evolução do projeto original com ideias inspiradas no OpenUltron
(https://github.com/codeWithNitish01/OpenUltron), sem copiar o código dele:
- palavra de ativação ("Jarvis") antes de executar comandos;
- comandos instantâneos, sem depender de IA;
- confirmação por voz antes de uma ação de encerramento;
- comando de ajuda listando o que o assistente sabe fazer.
"""

import datetime
import urllib.parse
import webbrowser

import pyttsx3
import speech_recognition as sr
import wikipedia

PALAVRA_ATIVACAO = "jarvis"
IDIOMA = "pt-BR"

SITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "whatsapp": "https://web.whatsapp.com",
}

# ---------------------------------------------------------------- voz (fala)
engine = pyttsx3.init()


def configurar_voz():
    """Escolhe uma voz em português, se houver, e ajusta a velocidade."""
    for voz in engine.getProperty("voices"):
        idiomas = [str(i).lower() for i in (voz.languages or [])]
        if any("pt" in i or "portuguese" in i for i in idiomas) or "brazil" in voz.name.lower():
            engine.setProperty("voice", voz.id)
            break
    engine.setProperty("rate", 180)


def falar(texto):
    """Faz o computador falar o texto fornecido."""
    print(f"Jarvis: {texto}")
    engine.say(texto)
    engine.runAndWait()


# ------------------------------------------------------------ voz (escuta)
def ouvir(timeout=6, limite_frase=10):
    """Captura áudio do microfone e converte em texto (minúsculas)."""
    reconhecedor = sr.Recognizer()
    try:
        with sr.Microphone() as fonte:
            print("Ouvindo...")
            reconhecedor.adjust_for_ambient_noise(fonte, duration=0.6)
            audio = reconhecedor.listen(fonte, timeout=timeout, phrase_time_limit=limite_frase)
    except sr.WaitTimeoutError:
        return ""
    except OSError:
        falar("Não encontrei um microfone funcionando.")
        return ""

    try:
        comando = reconhecedor.recognize_google(audio, language=IDIOMA)
        print(f"Você disse: {comando}")
        return comando.lower().strip()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        falar("Erro de conexão com o serviço de reconhecimento de voz.")
        return ""


# ---------------------------------------------------------------- comandos
def saudacao():
    hora = datetime.datetime.now().hour
    if hora < 12:
        falar("Bom dia!")
    elif hora < 18:
        falar("Boa tarde!")
    else:
        falar("Boa noite!")
    falar(f"Sou o seu Jarvis. Diga '{PALAVRA_ATIVACAO}' seguido de um comando. "
          "Se quiser, peça ajuda para ouvir o que eu sei fazer.")


def dizer_horas():
    falar(f"Agora são {datetime.datetime.now().strftime('%H:%M')}.")


def dizer_data():
    meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
             "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
    hoje = datetime.date.today()
    falar(f"Hoje é {hoje.day} de {meses[hoje.month - 1]} de {hoje.year}.")


def pesquisar_wikipedia(termo):
    if not termo:
        falar("Pesquisar sobre o quê?")
        termo = ouvir()
    if not termo:
        return
    falar("Pesquisando na Wikipédia...")
    wikipedia.set_lang("pt")
    try:
        resultado = wikipedia.summary(termo, sentences=2, auto_suggest=True)
        falar("De acordo com a Wikipédia:")
        falar(resultado)
    except wikipedia.exceptions.DisambiguationError:
        falar("Encontrei vários resultados com esse nome. Tente ser mais específico.")
    except wikipedia.exceptions.PageError:
        falar("Não encontrei nada sobre isso na Wikipédia.")
    except Exception:
        falar("Não consegui pesquisar agora.")


def pesquisar_google(termo):
    if not termo:
        falar("Pesquisar o quê no Google?")
        termo = ouvir()
    if not termo:
        return
    falar(f"Pesquisando {termo} no Google.")
    webbrowser.open("https://www.google.com/search?q=" + urllib.parse.quote_plus(termo))


def abrir_site(comando):
    for nome, url in SITES.items():
        if nome in comando:
            falar(f"Abrindo o {nome}.")
            webbrowser.open(url)
            return True
    return False


def ajuda():
    falar("Eu sei dizer as horas e a data, pesquisar na Wikipédia e no Google, "
          "e abrir YouTube, Google, Gmail, GitHub e WhatsApp Web. "
          "Para encerrar, diga desligar.")


def confirmar_desligamento():
    falar("Tem certeza que quer desligar? Diga sim ou não.")
    resposta = ouvir(timeout=5, limite_frase=4)
    return resposta.startswith("sim")


def executar_comando(comando):
    """Executa um comando já sem a palavra de ativação. Retorna False para encerrar."""
    if not comando:
        falar("Estou ouvindo. Qual é o comando?")
        comando = ouvir()
        if not comando:
            return True

    if "que horas" in comando or comando == "horas":
        dizer_horas()
    elif "que dia" in comando or "data de hoje" in comando:
        dizer_data()
    elif "wikipedia" in comando or "wikipédia" in comando or "pesquisar sobre" in comando:
        termo = (comando.replace("wikipedia", "").replace("wikipédia", "")
                 .replace("pesquisar sobre", "").replace("pesquise sobre", "").strip())
        pesquisar_wikipedia(termo)
    elif "pesquisar" in comando or "pesquise" in comando or "buscar" in comando:
        termo = (comando.replace("pesquisar", "").replace("pesquise", "")
                 .replace("buscar", "").replace("no google", "").strip())
        pesquisar_google(termo)
    elif comando.startswith("abrir") or comando.startswith("abra"):
        if not abrir_site(comando):
            falar("Não conheço esse site. Sei abrir YouTube, Google, Gmail, GitHub e WhatsApp.")
    elif "ajuda" in comando or "o que você sabe fazer" in comando:
        ajuda()
    elif "desligar" in comando or "fechar sistema" in comando:
        if confirmar_desligamento():
            falar("Até logo! Desligando os sistemas.")
            return False
        falar("Tudo bem, continuo por aqui.")
    else:
        falar("Não entendi esse comando. Diga ajuda para ouvir o que eu sei fazer.")
    return True


def executar_jarvis():
    configurar_voz()
    saudacao()
    while True:
        fala = ouvir(timeout=8, limite_frase=12)
        if not fala:
            continue
        if PALAVRA_ATIVACAO not in fala:
            continue  # ignora conversas que não chamam o Jarvis
        comando = fala.split(PALAVRA_ATIVACAO, 1)[1].strip(" ,.!?")
        if not executar_comando(comando):
            break


if __name__ == "__main__":
    executar_jarvis()
