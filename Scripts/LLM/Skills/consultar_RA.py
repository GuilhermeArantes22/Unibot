from pathlib import Path

import pandas as pd


ARQUIVO_CSV = Path(__file__).resolve().parents[3] / "DB" / "alunos.csv"


def consultarRA(ra):
    """Verifica se um RA existe no arquivo CSV dos alunos."""
    RAs = pd.read_csv(ARQUIVO_CSV)
    lista_RAs = [str(RA).strip() for RA in RAs["RA"].tolist()]
    valor_normalizado = str(ra).strip()

    return valor_normalizado in lista_RAs

