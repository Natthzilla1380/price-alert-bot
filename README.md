# 🔔 Price Alert Bot

Sistema em Python que monitora preços de produtos automaticamente e envia alertas por e-mail quando o valor cai abaixo do esperado.

---

## 🚀 Funcionalidades

- Monitora preço de produtos
- Web Scraping com BeautifulSoup
- Envio de e-mail automático
- Agendamento automático com schedule
- Fácil de configurar

---

## 🛠 Tecnologias utilizadas

- Python
- Requests
- BeautifulSoup4
- smtplib
- schedule

---

## 📦 Instalação

Clone o repositório:

```bash
git clone https://github.com/Natthzilla1380/price-alert-bot.git
```

Entre na pasta:

```bash
cd price-alert-bot
```

Instale as dependências:

```bash
py -m pip install requests beautifulsoup4 schedule
```

---

## ▶️ Como executar

Execute:

```bash
py app.py
```

---

## ⚙️ Configuração

No arquivo `app.py`, altere:

```python
URL = "LINK_DO_PRODUTO"

PRECO_DESEJADO = 3000

EMAIL_REMETENTE = "seuemail@gmail.com"

SENHA_EMAIL = "senha_de_app"

EMAIL_DESTINO = "destino@gmail.com"
```

---

## 🔐 Gmail

Para enviar e-mails pelo Gmail:

1. Ative a verificação em 2 etapas
2. Gere uma senha de aplicativo

---

## 📁 Estrutura do projeto

```bash
price-alert-bot/
│
├── app.py
├── README.md
└── requirements.txt
```

---

## 💡 Melhorias futuras

- Interface gráfica
- Dashboard web
- Suporte ao Mercado Livre
- Alertas via Telegram
- Histórico de preços

---

## 👨‍💻 Autor

Feito por Nathan.
