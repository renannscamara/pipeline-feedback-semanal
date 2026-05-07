import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from datetime import datetime
from dotenv import load_dotenv
import os
import time

# ==========================
# CONFIGURAÇÕES
# ==========================
load_dotenv()

ARQUIVO_PLANILHA = "clientes_veiculo.xlsx"
ARQUIVO_LOG = "log_feedback_veiculo.xlsx"

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ORIGEM = os.getenv("EMAIL_ORIGEM")
SENHA_APP = os.getenv("SENHA_APP")

# ==========================
# FUNÇÃO GERA HTML
# ==========================
def gerar_html(processo, nome, contrato, desconto):
    with open("feedback_atlas.html", "r", encoding="utf-8") as f:
        html_template = f.read()

    # Texto de negociação
    if desconto and not pd.isna(desconto):
        texto_negociacao = (
            f"Até o momento, conseguimos um <strong>desconto de {int(desconto)}%</strong>. "
            f"A negociação segue em andamento e nossa equipe está empenhada em alcançar o desconto acordado em contrato."
        )
    else:
        texto_negociacao = (
            "A negociação segue em andamento e nossa equipe está empenhada em alcançar o desconto acordado em contrato."
        )

    # Texto do processo
    if processo == "SIM":
        texto_processo = "Seu veículo encontra-se com um <strong>processo de busca e apreensão</strong>."
    elif processo == "SIM ( SIGILO )" or processo == "SIM (SIGILO)":
        texto_processo = "Seu veículo encontra-se com um <strong>processo de busca e apreensão em segredo de justiça</strong>."
    elif processo == "SIM CD01":
        texto_processo = "Seu veículo possui um <strong>processo de busca e apreensão</strong> e uma <strong>restrição CD01 no Detran</strong>."
    else:
        texto_processo = "Até o momento, <strong>não foi identificado processo de busca e apreensão</strong> para o seu veículo."

    html = (
        html_template
        .replace("{nome_cliente}", nome)
        .replace("{codigo_cliente}", f"{contrato}")
        .replace("{texto_negociacao}", texto_negociacao)
        .replace("{texto_processo}", texto_processo)
    )

    return html


# ==========================
# FUNÇÃO ENVIA E-MAIL HTML
# ==========================
def enviar_email(destinatario, assunto, html_content):
    msg = MIMEMultipart("related")
    msg["From"] = EMAIL_ORIGEM
    msg["To"] = destinatario
    msg["Subject"] = assunto

    msg_alternativo = MIMEMultipart("alternative")
    msg.attach(msg_alternativo)
    msg_alternativo.attach(MIMEText(html_content, "html", "utf-8"))

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_ORIGEM, SENHA_APP)
        server.sendmail(EMAIL_ORIGEM, destinatario, msg.as_string())


# ==========================
# EXECUÇÃO PRINCIPAL
# ==========================
df = pd.read_excel(ARQUIVO_PLANILHA)
log = []

for _, row in df.iterrows():
    nome = row["CLIENTE"]
    contrato = row["CONTRATO"]
    email = row["EMAIL"]
    processo = row["PROCESSO"]
    parcelas = row["PARCELAS EM ATRASO"]
    desconto = row["DESCONTO"]

    # Regra: se processo = "NÃO" e parcelas > 2 → "SIM ( SIGILO )"
    if processo == "NÃO" and parcelas > 2:
        processo = "SIM ( SIGILO )"

    assunto = f"FEEDBACK SEMANAL - {nome} - CT{contrato}"
    corpo_html = gerar_html(processo, nome, contrato, desconto)

    try:
        enviar_email(email, assunto, corpo_html)
        status = "Enviado"
        print(f"✅ E-mail enviado para {nome} ({email})")
    except Exception as e:
        status = f"Erro: {str(e)}"
        print(f"❌ Erro ao enviar para {nome} ({email}): {e}")

    log.append({
        "Data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "Cliente": nome,
        "Contrato": contrato,
        "Email": email,
        "Processo": processo,
        "Desconto": desconto,
        "Status": status
    })

    time.sleep(5)

pd.DataFrame(log).to_excel(ARQUIVO_LOG, index=False)
print("\n📬 Feedbacks finalizados. Log gerado com sucesso!")
