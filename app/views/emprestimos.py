"""Tela de registro e devolução de livros."""

from datetime import date, datetime, timedelta
import tkinter.messagebox as messagebox

import customtkinter as ctk

from app.config import AZUL, AZUL_ESCURO, BORDA, FUNDO, TEXTO_ESCURO, TEXTO_SECUNDARIO, TURMAS, TURNOS
from app.database import conectar


class SeletorData(ctk.CTkFrame):
    """Seletor de data com campos separados para dia, mês e ano."""

    def __init__(self, master, data_inicial=None):
        super().__init__(master, fg_color="transparent")
        data_inicial = data_inicial or date.today()
        anos = [str(ano) for ano in range(date.today().year - 1, date.today().year + 6)]
        self.dia = self._combo([f"{numero:02}" for numero in range(1, 32)], 64)
        self.mes = self._combo([f"{numero:02}" for numero in range(1, 13)], 64)
        self.ano = self._combo(anos, 82)
        self.dia.pack(side="left", padx=(0, 5))
        self.mes.pack(side="left", padx=5)
        self.ano.pack(side="left", padx=(5, 0))
        self.definir(data_inicial)

    def _combo(self, valores, largura):
        return ctk.CTkComboBox(self, values=valores, width=largura, state="readonly", fg_color="white", border_color=BORDA, button_color=AZUL, button_hover_color=AZUL_ESCURO)

    def definir(self, valor):
        self.dia.set(f"{valor.day:02}")
        self.mes.set(f"{valor.month:02}")
        self.ano.set(str(valor.year))

    def obter(self):
        return date(int(self.ano.get()), int(self.mes.get()), int(self.dia.get()))


class TelaEmprestimos(ctk.CTkToplevel):
    """Janela para registrar retiradas e devoluções."""

    def __init__(self, master):
        super().__init__(master)
        self.title("Biblioteca Escolar | Empréstimos")
        self.geometry("920x610")
        self.minsize(820, 540)
        self.configure(fg_color=FUNDO)
        self.protocol("WM_DELETE_WINDOW", self._encerrar_aplicacao)
        self.alunos_abertos = {}
        self.livros_abertos = {}
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self._montar_interface()
        self.atualizar_devolucoes()

    def _montar_interface(self):
        cabecalho = ctk.CTkFrame(self, fg_color="transparent")
        cabecalho.grid(row=0, column=0, padx=24, pady=(20, 0), sticky="ew")
        ctk.CTkButton(
            cabecalho,
            text="← Voltar ao início",
            command=self._voltar_inicio,
            fg_color="transparent",
            hover_color="#E0ECFF",
            text_color=AZUL,
            width=150,
            height=34,
        ).pack(anchor="w")

        abas = ctk.CTkTabview(self, fg_color="white", segmented_button_fg_color="#E2E8F0", segmented_button_selected_color=AZUL, segmented_button_selected_hover_color=AZUL_ESCURO, text_color=TEXTO_ESCURO)
        abas.grid(row=1, column=0, padx=24, pady=(10, 24), sticky="nsew")
        registro = abas.add("Registrar empréstimo")
        devolucao = abas.add("Registrar devolução")
        abas.set("Registrar empréstimo")
        self._montar_registro(registro)
        self._montar_devolucao(devolucao)

    def _montar_registro(self, aba):
        aba.grid_columnconfigure((0, 1), weight=1)
        self._titulo(aba, "Novo empréstimo", "Preencha os dados para registrar a retirada do livro.")
        self.livro = self._entrada(aba, "Nome do livro")
        self.aluno = self._entrada(aba, "Nome do aluno")
        self.livro.grid(row=2, column=0, padx=(24, 10), pady=(4, 14), sticky="ew")
        self.aluno.grid(row=2, column=1, padx=(10, 24), pady=(4, 14), sticky="ew")
        self._rotulo(aba, "Turma", 3, 0, (24, 10)); self._rotulo(aba, "Turno", 3, 1, (10, 24))
        self.turma = self._combo(aba, TURMAS); self.turno = self._combo(aba, TURNOS)
        self.turma.set(TURMAS[0]); self.turno.set(TURNOS[0])
        self.turma.grid(row=4, column=0, padx=(24, 10), pady=(3, 14), sticky="ew")
        self.turno.grid(row=4, column=1, padx=(10, 24), pady=(3, 14), sticky="ew")
        self._rotulo(aba, "Data de retirada", 5, 0, (24, 10)); self._rotulo(aba, "Devolução prevista", 5, 1, (10, 24))
        self.data_retirada = SeletorData(aba)
        self.data_prevista = SeletorData(aba, date.today() + timedelta(days=7))
        self.data_retirada.grid(row=6, column=0, padx=(24, 10), pady=(3, 22), sticky="w")
        self.data_prevista.grid(row=6, column=1, padx=(10, 24), pady=(3, 22), sticky="w")
        ctk.CTkButton(aba, text="Registrar empréstimo", command=self.registrar, fg_color=AZUL, hover_color=AZUL_ESCURO, height=44, font=ctk.CTkFont(size=15, weight="bold")).grid(row=7, column=0, columnspan=2, padx=24, pady=(0, 26), sticky="ew")

    def _montar_devolucao(self, aba):
        aba.grid_columnconfigure(0, weight=1)
        self._titulo(aba, "Registrar devolução", "Selecione o aluno e escolha o livro que será devolvido.")
        self._rotulo(aba, "Aluno", 2, 0, 24)
        self.aluno_devolucao = self._combo(aba, ["Nenhum empréstimo em aberto"], self.carregar_livros_aluno)
        self.aluno_devolucao.grid(row=3, column=0, padx=24, pady=(3, 16), sticky="ew")
        self._rotulo(aba, "Livro emprestado", 4, 0, 24)
        self.livro_devolucao = self._combo(aba, ["Selecione um aluno primeiro"])
        self.livro_devolucao.grid(row=5, column=0, padx=24, pady=(3, 24), sticky="ew")
        ctk.CTkButton(aba, text="Confirmar devolução", command=self.registrar_devolucao, fg_color=AZUL, hover_color=AZUL_ESCURO, height=44, font=ctk.CTkFont(size=15, weight="bold")).grid(row=6, column=0, padx=24, pady=(0, 12), sticky="ew")
        ctk.CTkButton(aba, text="Atualizar lista", command=self.atualizar_devolucoes, fg_color="transparent", border_width=1, border_color="#93C5FD", text_color=AZUL, hover_color="#EFF6FF", height=38).grid(row=7, column=0, padx=24, pady=(0, 26), sticky="ew")

    def _titulo(self, aba, titulo, descricao):
        ctk.CTkLabel(aba, text=titulo, font=ctk.CTkFont(size=23, weight="bold"), text_color=TEXTO_ESCURO).grid(row=0, column=0, columnspan=2, padx=24, pady=(25, 3), sticky="w")
        ctk.CTkLabel(aba, text=descricao, text_color=TEXTO_SECUNDARIO).grid(row=1, column=0, columnspan=2, padx=24, pady=(0, 20), sticky="w")

    def _rotulo(self, aba, texto, linha, coluna, margem):
        ctk.CTkLabel(aba, text=texto, text_color="#334155", font=ctk.CTkFont(weight="bold")).grid(row=linha, column=coluna, padx=margem, sticky="w")

    def _entrada(self, aba, texto):
        return ctk.CTkEntry(aba, placeholder_text=texto, height=40, fg_color="white", border_color=BORDA)

    def _combo(self, aba, valores, comando=None):
        return ctk.CTkComboBox(aba, values=valores, state="readonly", command=comando, height=40, fg_color="white", border_color=BORDA, button_color=AZUL, button_hover_color=AZUL_ESCURO)

    def registrar(self):
        livro, aluno = self.livro.get().strip(), self.aluno.get().strip()
        if not livro or not aluno:
            messagebox.showwarning("Dados incompletos", "Informe o nome do livro e do aluno.", parent=self)
            return
        try:
            retirada, prevista = self.data_retirada.obter(), self.data_prevista.obter()
        except ValueError:
            messagebox.showwarning("Data inválida", "Escolha uma data válida.", parent=self)
            return
        if prevista < retirada:
            messagebox.showwarning("Datas inválidas", "A data de devolução não pode ser anterior à retirada.", parent=self)
            return
        with conectar() as conexao:
            conexao.execute("INSERT INTO emprestimos (livro_nome, responsavel, turma, turno, data_retirada, data_prevista_devolucao) VALUES (?, ?, ?, ?, ?, ?)", (livro, aluno, self.turma.get(), self.turno.get(), retirada.isoformat(), prevista.isoformat()))
        self._limpar_formulario()
        self.atualizar_devolucoes()
        messagebox.showinfo("Empréstimo registrado", "O empréstimo foi salvo com sucesso.", parent=self)

    def atualizar_devolucoes(self):
        with conectar() as conexao:
            emprestimos = conexao.execute("SELECT id, responsavel, turma, turno FROM emprestimos WHERE data_devolucao IS NULL ORDER BY responsavel, turma, turno").fetchall()
        self.alunos_abertos = {}
        for emprestimo in emprestimos:
            nome = f"{emprestimo['responsavel']} · {emprestimo['turma']} · {emprestimo['turno']}"
            self.alunos_abertos.setdefault(nome, []).append(emprestimo["id"])
        opcoes = list(self.alunos_abertos) or ["Nenhum empréstimo em aberto"]
        self.aluno_devolucao.configure(values=opcoes)
        self.aluno_devolucao.set(opcoes[0])
        self.carregar_livros_aluno(opcoes[0])

    def carregar_livros_aluno(self, aluno):
        ids = self.alunos_abertos.get(aluno, [])
        self.livros_abertos = {}
        if ids:
            marcadores = ", ".join("?" for _ in ids)
            with conectar() as conexao:
                emprestimos = conexao.execute(f"SELECT id, livro_nome, data_prevista_devolucao FROM emprestimos WHERE id IN ({marcadores}) ORDER BY data_prevista_devolucao", ids).fetchall()
            for emprestimo in emprestimos:
                texto = (
                    f"{emprestimo['livro_nome']} · devolução: "
                    f"{self._formatar_data(emprestimo['data_prevista_devolucao'])} "
                    f"· registro nº {emprestimo['id']}"
                )
                self.livros_abertos[texto] = emprestimo["id"]
        opcoes = list(self.livros_abertos) or ["Nenhum livro em aberto"]
        self.livro_devolucao.configure(values=opcoes)
        self.livro_devolucao.set(opcoes[0])

    def registrar_devolucao(self):
        emprestimo_id = self.livros_abertos.get(self.livro_devolucao.get())
        if not emprestimo_id:
            messagebox.showwarning("Seleção necessária", "Escolha o aluno e o livro devolvido.", parent=self)
            return
        with conectar() as conexao:
            conexao.execute("UPDATE emprestimos SET data_devolucao = ? WHERE id = ?", (date.today().isoformat(), emprestimo_id))
        self.atualizar_devolucoes()
        messagebox.showinfo("Devolução registrada", "A devolução foi registrada com a data de hoje.", parent=self)

    def _voltar_inicio(self):
        """Fecha esta tela e torna a janela inicial visível novamente."""
        self.master.deiconify()
        self.destroy()

    def _encerrar_aplicacao(self):
        """Ao fechar a janela de empréstimos, encerra todo o sistema."""
        self.master.destroy()

    def _limpar_formulario(self):
        self.livro.delete(0, "end")
        self.aluno.delete(0, "end")
        self.turma.set(TURMAS[0])
        self.turno.set(TURNOS[0])
        self.data_retirada.definir(date.today())
        self.data_prevista.definir(date.today() + timedelta(days=7))

    @staticmethod
    def _formatar_data(valor):
        return datetime.strptime(valor, "%Y-%m-%d").strftime("%d/%m/%Y")
