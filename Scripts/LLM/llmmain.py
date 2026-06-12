import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

try:
    from Scripts.LLM.Skills.trocarsenha import trocar_senha_usando_RA
except ImportError:
    from Skills.trocarsenha import trocar_senha_usando_RA


PROJECT_ROOT = Path(__file__).resolve().parents[3]
load_dotenv(PROJECT_ROOT / ".env", override=False)

GEMINI_KEY = os.getenv("GEMINI_KEY")
GEMINI_INSTRUCTIONS = os.getenv("GEMINI_INSTRUCTIONS", "Responda de forma clara e útil.")

client = genai.Client(api_key=GEMINI_KEY) if GEMINI_KEY else None

MEMORIA_VOLATIL = []


def _tool_trocar_senha():
    return types.Tool(
        function_declarations=[
            types.FunctionDeclaration(
                name="trocar_senha_usando_RA",
                description="Inicia ou conclui a troca de senha de um aluno pelo RA.",
                parametersJsonSchema={
                    "type": "object",
                    "properties": {
                        "user_RA": {
                            "type": "string",
                            "description": "RA do aluno que deseja trocar a senha.",
                        },
                        "codigo_digitado": {
                            "type": "string",
                            "description": "Código de confirmação enviado por e-mail, quando já houver sido enviado.",
                        },
                    },
                    "required": ["user_RA"],
                    "additionalProperties": False,
                },
            )
        ]
    )


def limpar_memoria_volatil():
    MEMORIA_VOLATIL.clear()


def _montar_contexto(pergunta):
    linhas = []

    for troca in MEMORIA_VOLATIL:
        linhas.append(f"Usuário: {troca['pergunta']}")
        linhas.append(f"Assistente: {troca['resposta']}")

    linhas.append(f"Usuário: {pergunta}")
    return "\n".join(linhas)


def _executar_chamada_de_funcao(part):
    if not getattr(part, "function_call", None):
        return None

    nome_funcao = part.function_call.name
    argumentos = dict(part.function_call.args or {})

    if nome_funcao == "trocar_senha_usando_RA":
        return trocar_senha_usando_RA(**argumentos)

    raise ValueError(f"Função não suportada: {nome_funcao}")


def gerar_resposta(pergunta):
    if not client:
        return "Configure a variável GEMINI_KEY no arquivo .env para usar o assistente."

    contexto = _montar_contexto(pergunta)

    config = types.GenerateContentConfig(
        system_instruction=GEMINI_INSTRUCTIONS,
        tools=[_tool_trocar_senha()],
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=contexto,
        config=config,
    )

    resposta = response.text or str(response)

    if response.candidates:
        partes = getattr(response.candidates[0].content, "parts", []) or []
        chamadas = [part for part in partes if getattr(part, "function_call", None)]

        if chamadas:
            respostas_funcao = []
            for parte in chamadas:
                resultado = _executar_chamada_de_funcao(parte)
                respostas_funcao.append(
                    types.Part.from_function_response(
                        name=parte.function_call.name,
                        response={"result": resultado},
                    )
                )

            resposta_final = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=[
                    contexto,
                    response.candidates[0].content,
                    types.Content(role="user", parts=respostas_funcao),
                ],
                config=config,
            )
            resposta = resposta_final.text or str(resposta_final)
    MEMORIA_VOLATIL.append({"pergunta": pergunta, "resposta": resposta})

    return resposta



