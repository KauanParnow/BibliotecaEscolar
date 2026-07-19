"""Configurações compartilhadas pelo aplicativo."""

from pathlib import Path

PASTA_RAIZ = Path(__file__).resolve().parent.parent
CAMINHO_BANCO = PASTA_RAIZ / "biblioteca.db"

AZUL = "#2563EB"
AZUL_ESCURO = "#1D4ED8"
FUNDO = "#F5F8FC"
TEXTO_ESCURO = "#1E3A5F"
TEXTO_SECUNDARIO = "#64748B"
BORDA = "#CBD5E1"

TURMAS = [f"{ano}º ano" for ano in range(1, 10)]
TURNOS = ["Manhã", "Tarde"]
