import pandas as pd
import random

# ==================================================
# CONFIGURAÇÕES
# ==================================================

# Quantidade total de usuários a serem criados
# (incluindo o usuário de teste)
QUANTIDADE_USUARIOS = 10

# Nome do arquivo CSV
ARQUIVO_CSV = r"DB\alunos.csv"

# ==================================================
# DADOS DO USUÁRIO DE TESTE (SEMPRE OS MESMOS)
# ==================================================

TESTE_ID = 1
TESTE_RA = "2026000001"
TESTE_NOME = "Aluno Teste"
TESTE_EMAIL = "guilhermearantes060@gmail.com"
TESTE_SENHA = "123456"

# ==================================================
# DADOS PARA GERAÇÃO DOS ALUNOS FICTÍCIOS
# ==================================================

nomes = [
    "João", "Maria", "Pedro", "Ana", "Lucas", "Julia",
    "Gabriel", "Beatriz", "Rafael", "Larissa", "Gustavo",
    "Amanda", "Felipe", "Camila", "Bruno", "Isabela",
    "Thiago", "Mariana", "Vinicius", "Carolina"
]

sobrenomes = [
    "Silva", "Santos", "Oliveira", "Souza", "Pereira",
    "Costa", "Rodrigues", "Almeida", "Nascimento",
    "Lima", "Araújo", "Fernandes", "Gomes", "Martins"
]

# ==================================================
# GERAÇÃO DOS DADOS
# ==================================================

alunos = []

# Adiciona o usuário de teste
alunos.append({
    "ID": TESTE_ID,
    "RA": TESTE_RA,
    "Nome do Aluno": TESTE_NOME,
    "Email": TESTE_EMAIL,
    "Senha": TESTE_SENHA
})

ras_utilizados = {TESTE_RA}

# Gera os demais usuários
for i in range(2, QUANTIDADE_USUARIOS + 1):

    nome = f"{random.choice(nomes)} {random.choice(sobrenomes)}"

    # Garante que o RA seja único
    while True:
        ra = f"2026{random.randint(100000, 999999)}"

        if ra not in ras_utilizados:
            ras_utilizados.add(ra)
            break

    # Gera o e-mail
    email = (
        nome.lower()
        .replace(" ", ".")
        .replace("ã", "a")
        .replace("á", "a")
        .replace("â", "a")
        .replace("é", "e")
        .replace("ê", "e")
        .replace("í", "i")
        .replace("ó", "o")
        .replace("ô", "o")
        .replace("ú", "u")
        .replace("ç", "c")
        + "@gmail.com"
    )

    # Gera uma senha aleatória de 6 dígitos
    senha = str(random.randint(100000, 999999))

    alunos.append({
        "ID": i,
        "RA": ra,
        "Nome do Aluno": nome,
        "Email": email,
        "Senha": senha
    })

# ==================================================
# CRIA O DATAFRAME E EXPORTA PARA CSV
# ==================================================

df = pd.DataFrame(alunos)

df.to_csv(
    ARQUIVO_CSV,
    index=False,
    encoding="utf-8-sig"
)

# ==================================================
# EXIBE INFORMAÇÕES
# ==================================================

print(f"{len(df)} alunos gerados com sucesso!")
print(f"Arquivo salvo como '{ARQUIVO_CSV}'")

print("\nPrimeiros registros:")
print(df.head())

print("\nUsuário de teste:")
print(f"RA: {TESTE_RA}")
print(f"Senha: {TESTE_SENHA}")