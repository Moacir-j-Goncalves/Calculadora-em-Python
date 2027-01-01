# 🧮 Calculadora em Python

Uma calculadora desenvolvida em **Python**, utilizando **Tkinter** para a interface gráfica e uma estrutura modular para organização do código.

O projeto foi desenvolvido com foco em boas práticas de programação, organização, segurança na avaliação de expressões matemáticas e testes automatizados.

## 🚀 Funcionalidades

- Operações de adição, subtração, multiplicação e divisão.
- Cálculo de módulo.
- Suporte a expressões matemáticas com parênteses.
- Operações com números positivos e negativos.
- Validação de expressões matemáticas.
- Tratamento de erros, incluindo divisão por zero.
- Avaliação de expressões utilizando a biblioteca `ast`, sem utilizar `eval()`.
- Testes automatizados com `unittest`.

## 🛠️ Tecnologias utilizadas

- **Python 3.12+**
- **Tkinter** – Interface gráfica.
- **AST** – Análise e avaliação segura de expressões.
- **Unittest** – Testes automatizados.
- **Git e GitHub** – Versionamento do projeto.

## 📁 Estrutura do projeto

```text
Calculadora-em-Python/
│
├── src/
│   ├── config.py
│   ├── main.py
│   ├── __init__.py
│   │
│   ├── interface/
│   │   ├── __init__.py
│   │   ├── botoes.py
│   │   └── janela.py
│   │
│   └── logica/
│       ├── __init__.py
│       └── operacoes.py
│
├── tests/
│   ├── __init__.py
│   └── test_operacoes.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## 💻 Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/Moacir-j-Goncalves/Calculadora-em-Python.git
```

### 2. Entre na pasta do projeto

```bash
cd Calculadora-em-Python
```

### 3. Execute a calculadora

Na pasta raiz do projeto, execute:

```bash
python -m src.main
```

## 🧪 Executando os testes

O projeto utiliza `unittest` para verificar o funcionamento das operações matemáticas.

Para executar todos os testes, utilize:

```bash
python -m unittest discover -s tests -v
```

Os testes verificam:

- Soma.
- Subtração.
- Multiplicação.
- Divisão.
- Módulo.
- Parênteses.
- Números negativos.
- Divisão por zero.
- Expressões vazias.
- Operações não permitidas.
- Entradas inválidas.
- Valores booleanos.

## 🔒 Segurança e validação

A avaliação das expressões matemáticas utiliza o módulo `ast` do Python, permitindo analisar e executar somente operações previamente autorizadas.

O projeto não utiliza `eval()`, evitando a execução direta de código arbitrário inserido pelo usuário.

## 📚 Organização do código

O projeto está dividido em módulos com responsabilidades específicas:

| Diretório/arquivo | Responsabilidade |
|---|---|
| `src/main.py` | Inicialização da aplicação |
| `src/config.py` | Configurações gerais |
| `src/interface/` | Interface gráfica |
| `src/logica/` | Operações matemáticas |
| `tests/` | Testes automatizados |

## 🎯 Objetivo do projeto

Este projeto faz parte da minha jornada de aprendizado em **Desenvolvimento de Sistemas**, aplicando conceitos de Python, programação modular