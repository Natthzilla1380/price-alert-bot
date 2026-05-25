import requests
from bs4 import BeautifulSoup
import smtplib
import schedule
import time

# ==============================
# CONFIGURAÇÕES
# ==============================

# COLOQUE O LINK DO PRODUTO
URL = "https://www.mercadolivre.com.br/"

# PREÇO QUE VOCÊ QUER RECEBER ALERTA
PRECO_DESEJADO = 200

EMAIL_REMETENTE = "seuemail@gmail.com"
SENHA_EMAIL = "sua_senha_de_app"
EMAIL_DESTINO = "destino@gmail.com"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    )
}


# ==============================
# FUNÇÃO PARA PEGAR PREÇO
# ==============================

def verificar_preco():

    try:
        resposta = requests.get(URL, headers=HEADERS)

        soup = BeautifulSoup(resposta.text, "html.parser")

        # Tenta encontrar preço
        preco_elemento = soup.find("span", class_="andes-money-amount__fraction")

        if preco_elemento is None:
            print("Não foi possível encontrar o preço.")
            return

        preco = preco_elemento.text

        preco = (
            preco.replace(".", "")
            .replace(",", ".")
            .strip()
        )

        preco = float(preco)

        print(f"Preço atual: R$ {preco}")

        # Verifica se caiu
        if preco <= PRECO_DESEJADO:
            enviar_email(preco)

    except Exception as erro:
        print("Erro:", erro)


# ==============================
# ENVIAR EMAIL
# ==============================

def enviar_email(preco):

    try:
        assunto = "🔥 Preço Baixou!"

        mensagem = f"""
O produto caiu de preço!

Preço atual: R$ {preco}

Link:
{URL}
"""

        email_texto = f"Subject:{assunto}\n\n{mensagem}"

        servidor = smtplib.SMTP("smtp.gmail.com", 587)

        servidor.starttls()

        servidor.login(EMAIL_REMETENTE, SENHA_EMAIL)

        servidor.sendmail(
            EMAIL_REMETENTE,
            EMAIL_DESTINO,
            email_texto.encode("utf-8")
        )

        servidor.quit()

        print("✅ Email enviado com sucesso!")

    except Exception as erro:
        print("Erro ao enviar email:", erro)


# ==============================
# AGENDAMENTO
# ==============================

# VERIFICA A CADA 10 SEGUNDOS
schedule.every(10).seconds.do(verificar_preco)

print("🔔 Monitorando preços...")

while True:
    schedule.run_pending()
    time.sleep(1)