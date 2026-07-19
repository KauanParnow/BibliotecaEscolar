# Biblioteca Escolar

Sistema simples para registrar empréstimos e devoluções de livros em uma biblioteca escolar.

O projeto foi pensado para escolas pequenas: não exige um cadastro prévio de livros ou alunos. Basta informar o livro, o aluno, a turma, o turno e as datas do empréstimo.

## Funcionalidades

- Registro de empréstimos de livros
- Seleção de turma do 1º ao 9º ano
- Seleção de turno: manhã ou tarde
- Seleção de data de retirada e devolução prevista
- Devolução por aluno e livro selecionado
- Armazenamento local dos dados com SQLite

## Tecnologias

- Python 3.13 ou superior
- CustomTkinter
- SQLite

## Estrutura do projeto

```text
Biblioteca Escolar/
├── app/
│   ├── config.py              # Cores, caminhos e opções da interface
│   ├── database.py            # Criação e acesso ao banco de dados
│   └── views/
│       └── emprestimos.py     # Tela de empréstimos e devoluções
├── assets/                    # Espaço para imagens e outros recursos
├── main.py                    # Arquivo inicial do programa
├── requirements.txt           # Dependências do projeto
└── biblioteca.db              # Banco criado automaticamente
```

## Como executar

### 1. Instale o Python

Baixe o Python pelo site oficial: <https://www.python.org/downloads/>.

Durante a instalação, marque a opção **Add Python to PATH**.

### 2. Abra o terminal na pasta do projeto

No Windows, abra o PowerShell dentro da pasta `Biblioteca Escolar`.

### 3. Crie e ative o ambiente virtual

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a ativação, execute uma única vez:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Depois repita o comando de ativação.

### 4. Instale as dependências

```powershell
pip install -r requirements.txt
```

### 5. Inicie o sistema

```powershell
python main.py
```

## Como usar

1. Clique em **Abrir controle de empréstimos**.
2. Na aba **Registrar empréstimo**, informe livro, aluno, turma, turno e as datas.
3. Clique em **Registrar empréstimo**.
4. Na aba **Registrar devolução**, escolha o aluno e o livro devolvido.
5. Clique em **Confirmar devolução**.

## Banco de dados

O arquivo `biblioteca.db` é criado automaticamente ao iniciar o sistema. Ele guarda os empréstimos registrados, incluindo os que já foram devolvidos.

Durante o desenvolvimento, o banco fica na pasta principal do projeto. Caso o sistema seja transformado em um arquivo `.exe`, o banco será criado na mesma pasta do executável.
