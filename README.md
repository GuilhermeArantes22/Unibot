# UniBot
O unibot é um projeto academico, seu foco é a criação de um agente de IA que possa auxiliar os alunos com questões envolvendo a secretaria da univaersidade.
Contem uma aplicação desktop com interface PySide6 e integração com Gemini para assistência ao aluno.
atualmente o Unibot possui uma Skill de "Trocar a senha", validando no Banco de dados e enviando um código de segurança por email.

## Requisitos

- Python 3.10+
- pip

## Instalação

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Execução

```bash
python main.py
```

## Variáveis de ambiente

Crie um arquivo `.env` com as variáveis:

```env
GEMINI_KEY=sua_chave_gemini
GEMINI_INSTRUCTIONS=Instruções do assistente
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_REMETENTE=seu_email@gmail.com
EMAIL_PASSWORD=sua_senha_de_app
EMAIL_USE_TLS=True
```

> Para envio de e-mail, use senha de app do Gmail quando houver verificação em duas etapas.
