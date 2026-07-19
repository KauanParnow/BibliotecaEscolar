"""Configurações compartilhadas pelo aplicativo."""

import sys
from pathlib import Path

PASTA_RAIZ = Path(__file__).resolve().parent.parent


def obter_pasta_dados():
    """Define onde arquivos criados pelo programa devem ser armazenados."""
    if getattr(sys, "frozen", False):
        # Em um executável, mantém o banco ao lado do arquivo .exe.
        return Path(sys.executable).resolve().parent
    return PASTA_RAIZ


CAMINHO_BANCO = obter_pasta_dados() / "biblioteca.db"

AZUL = "#2563EB"
AZUL_ESCURO = "#1D4ED8"
FUNDO = "#F5F8FC"
TEXTO_ESCURO = "#1E3A5F"
TEXTO_SECUNDARIO = "#64748B"
BORDA = "#CBD5E1"

TURMAS = [f"{ano}º ano" for ano in range(1, 10)]
TURNOS = ["Manhã", "Tarde"]
