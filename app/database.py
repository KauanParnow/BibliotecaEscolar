"""Funções responsáveis pelo armazenamento dos empréstimos."""

import sqlite3

from app.config import CAMINHO_BANCO


def conectar():
    """Abre uma conexão e permite acessar colunas pelo nome."""
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabelas():
    """Cria a tabela principal e atualiza bancos de versões anteriores."""
    with conectar() as conexao:
        colunas = [linha["name"] for linha in conexao.execute("PRAGMA table_info(emprestimos)")]

        if not colunas:
            _criar_tabela(conexao)
        elif "livro_nome" not in colunas:
            _migrar_banco_antigo(conexao)
        else:
            _adicionar_colunas_faltantes(conexao, colunas)

        conexao.execute(
            """
            CREATE INDEX IF NOT EXISTS idx_emprestimos_abertos
            ON emprestimos (data_devolucao, responsavel, turma, turno)
            """
        )


def _criar_tabela(conexao):
    conexao.execute(
        """
        CREATE TABLE emprestimos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            livro_nome TEXT NOT NULL,
            responsavel TEXT NOT NULL,
            turma TEXT NOT NULL,
            turno TEXT NOT NULL,
            data_retirada TEXT NOT NULL,
            data_prevista_devolucao TEXT NOT NULL,
            data_devolucao TEXT
        )
        """
    )


def _adicionar_colunas_faltantes(conexao, colunas):
    """Mantém compatibilidade com a primeira versão simplificada."""
    if "turma" not in colunas:
        conexao.execute("ALTER TABLE emprestimos ADD COLUMN turma TEXT NOT NULL DEFAULT ''")
    if "turno" not in colunas:
        conexao.execute("ALTER TABLE emprestimos ADD COLUMN turno TEXT NOT NULL DEFAULT ''")


def _migrar_banco_antigo(conexao):
    """Converte o modelo que usava tabelas separadas de alunos e livros."""
    conexao.execute("ALTER TABLE emprestimos RENAME TO emprestimos_antigos")
    _criar_tabela(conexao)
    conexao.execute(
        """
        INSERT INTO emprestimos (
            livro_nome, responsavel, turma, turno,
            data_retirada, data_prevista_devolucao, data_devolucao
        )
        SELECT
            COALESCE(l.titulo, 'Livro não informado'),
            COALESCE(a.nome, 'Aluno não informado'),
            COALESCE(a.turma, ''), '',
            e.data_emprestimo, e.data_emprestimo, e.data_devolucao
        FROM emprestimos_antigos e
        LEFT JOIN livros l ON l.id = e.livro_id
        LEFT JOIN alunos a ON a.id = e.aluno_id
        """
    )
    conexao.execute("DROP TABLE emprestimos_antigos")
