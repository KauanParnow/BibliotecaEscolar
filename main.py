"""Ponto de entrada do sistema de empréstimos da biblioteca escolar."""

import customtkinter as ctk

from app.config import AZUL, AZUL_ESCURO, FUNDO
from app.database import criar_tabelas
from app.views.emprestimos import TelaEmprestimos

class AplicacaoBiblioteca(ctk.CTk):
    """Janela inicial do sistema."""

    def __init__(self):
        super().__init__()
        self.title("Biblioteca Escolar")
        self.geometry("680x470")
        self.minsize(680, 470)
        self.maxsize(680, 470)
        self.configure(fg_color=FUNDO)
        self._criar_interface()

    def _criar_interface(self):
        faixa = ctk.CTkFrame(self, fg_color=AZUL, corner_radius=0, height=155)
        faixa.pack(fill="x")
        faixa.pack_propagate(False)

        ctk.CTkLabel(
            faixa,
            text="Biblioteca Escolar",
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color="white",
        ).pack(pady=(38, 4))
        ctk.CTkLabel(
            faixa,
            text="Controle de empréstimos de livros",
            font=ctk.CTkFont(size=16),
            text_color="#DBEAFE",
        ).pack()

        cartao = ctk.CTkFrame(self, fg_color="white", corner_radius=18)
        cartao.pack(fill="x", padx=70, pady=(42, 0))
        ctk.CTkLabel(
            cartao,
            text="Empréstimos e devoluções",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#1E3A5F",
        ).pack(pady=(28, 6))
        ctk.CTkLabel(
            cartao,
            text="Registre livros retirados e acompanhe as devoluções.",
            text_color="#64748B",
        ).pack(pady=(0, 22))
        ctk.CTkButton(
            cartao,
            text="Abrir controle de empréstimos",
            command=self._abrir_emprestimos,
            fg_color=AZUL,
            hover_color=AZUL_ESCURO,
            height=46,
            font=ctk.CTkFont(size=15, weight="bold"),
        ).pack(fill="x", padx=40, pady=(0, 18))
        ctk.CTkButton(
            cartao,
            text="Sair",
            command=self.destroy,
            fg_color="transparent",
            hover_color="#EFF6FF",
            text_color=AZUL,
            height=34,
        ).pack(pady=(0, 20))

    def _abrir_emprestimos(self):
        self.withdraw()
        TelaEmprestimos(self)


if __name__ == "__main__":
    criar_tabelas()
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    AplicacaoBiblioteca().mainloop()
