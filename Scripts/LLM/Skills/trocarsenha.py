import os
import random
import smtplib
from email.mime.text import MIMEText
from pathlib import Path

from smtplib import SMTPAuthenticationError

import pandas as pd
from dotenv import load_dotenv

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from consultar_RA import consultarRA


ARQUIVO_USER = Path(__file__).resolve().parents[3] / "DB" / "alunos.csv"
ENV_FILE = Path(__file__).resolve().parents[3] / ".env"

load_dotenv(dotenv_path=ENV_FILE, override=False)

EMAIL_HOST = os.getenv("EMAIL_HOST", "smtp.gmail.com")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", "587"))
EMAIL_REMETENTE = os.getenv("EMAIL_REMETENTE")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_USE_TLS = str(os.getenv("EMAIL_USE_TLS", "True")).lower() in ("1", "true", "yes")

CODIGOS_CONFIRMACAO = {}


def enviar_email_confirmacao(email_destino: str, codigo_confirmacao: int) -> bool:
    if not EMAIL_REMETENTE or not EMAIL_PASSWORD:
        raise RuntimeError("Configure EMAIL_REMETENTE e EMAIL_PASSWORD no ambiente para enviar o e-mail.")

    corpo = (
        "Olá!\n\n"
        f"Seu código de confirmação para troca de senha é: {codigo_confirmacao}\n\n"
        "Digite esse código no terminal para continuar com a troca de senha."
    )

    mensagem = MIMEText(corpo, "plain", "utf-8")
    mensagem["Subject"] = "Código de confirmação para troca de senha"
    mensagem["From"] = EMAIL_REMETENTE
    mensagem["To"] = email_destino

    try:
        with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as servidor:
            if EMAIL_USE_TLS:
                servidor.starttls()
            servidor.login(EMAIL_REMETENTE, EMAIL_PASSWORD)
            servidor.sendmail(EMAIL_REMETENTE, [email_destino], mensagem.as_string())
    except SMTPAuthenticationError as erro:
        raise RuntimeError(
            "Falha na autenticação SMTP do Gmail. "
            "Se sua conta tiver verificação em duas etapas, use uma senha de app do Google. "
            "Atualize EMAIL_REMETENTE e EMAIL_PASSWORD no arquivo .env."
        ) from erro

    print(f"Código enviado para o e-mail: {email_destino}")
    return True


def trocar_senha_usando_RA(user_RA: str, codigo_digitado: str | None = None) -> dict:
    """Inicia ou conclui a troca de senha de um aluno pelo RA.

    Se `codigo_digitado` for omitido, envia um código para o e-mail cadastrado
    e aguarda a confirmação em uma segunda chamada.
    """
    ra_normalizado = str(user_RA).strip()

    if not consultarRA(ra_normalizado):
        return {"status": "erro", "mensagem": "RA não encontrado no sistema."}

    db = pd.read_csv(ARQUIVO_USER)
    db["RA"] = db["RA"].astype(str).str.strip()
    indice = db.index[db["RA"] == ra_normalizado]

    if indice.empty:
        return {"status": "erro", "mensagem": "RA não encontrado no CSV."}

    email_usuario = db.loc[indice[0], "Email"]

    if codigo_digitado is None:
        codigo_confirmacao = random.randint(100000, 999999)
        CODIGOS_CONFIRMACAO[ra_normalizado] = {
            "codigo": codigo_confirmacao,
            "email": email_usuario,
        }
        enviar_email_confirmacao(email_usuario, codigo_confirmacao)
        return {
            "status": "aguardando_confirmacao",
            "mensagem": "Código de confirmação enviado para o e-mail cadastrado. Envie o código para concluir a troca.",
            "email": email_usuario,
            "ra": ra_normalizado,
        }

    dados_confirmacao = CODIGOS_CONFIRMACAO.get(ra_normalizado)
    if not dados_confirmacao or str(codigo_digitado).strip() != str(dados_confirmacao["codigo"]):
        return {"status": "erro", "mensagem": "Código de confirmação incorreto. A senha não foi alterada."}

    nova_senha = random.randint(100000, 999999)
    db.loc[indice[0], "Senha"] = nova_senha
    db.to_csv(ARQUIVO_USER, index=False, encoding="utf-8-sig")
    CODIGOS_CONFIRMACAO.pop(ra_normalizado, None)

    return {
        "status": "ok",
        "mensagem": f"Senha atualizada com sucesso para o RA {ra_normalizado}!",
        "nova_senha": nova_senha,
    }
