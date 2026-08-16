# 📝 Gerenciador de Tarefas (To-Do List) em Python

Aplicação de linha de comando (CLI) para gerenciamento de tarefas, desenvolvida em Python puro como parte dos meus estudos de lógica de programação e estruturas de dados.

## 📌 Sobre o projeto

Este é um sistema simples de lista de tarefas que roda diretamente no terminal. O usuário pode adicionar, listar, remover e marcar tarefas como concluídas, tudo através de um menu interativo que fica em execução até que o usuário escolha sair.

O projeto foi construído utilizando apenas recursos nativos da linguagem Python, sem bibliotecas externas, com foco em praticar laços de repetição, condicionais e manipulação de listas.

## ⚙️ Funcionalidades

O sistema oferece um menu com as seguintes opções:

- **[1] Adicionar Tarefa** — insere uma nova tarefa na lista
- **[2] Listar Tarefas** — exibe todas as tarefas cadastradas, numeradas
- **[3] Remover Tarefa** — remove uma tarefa a partir do número exibido na listagem
- **[4] Marcar como Concluída** — sinaliza uma tarefa como concluída (adicionando um `*` ao final do texto)
- **[5] Sair** — encerra o programa

- ## 🚀 Como executar

```bash
# Clone o repositório
git clone git@github.com:Igor-Nogara/To-Do-List-Python.git

# Entre na pasta do projeto
cd CRUD-simples(python)

# Execute o programa
python main.py
```

> Requisito: Python 3 instalado na máquina.

## 🛠️ Tecnologias utilizadas

- **Python 3**
- Módulo `time` (função `sleep`, usada para dar um pequeno delay nas mensagens de feedback)

## 🧠 Conceitos praticados

- Estrutura de repetição
- Estruturas condicionais
- Manipulação de listas
- Validação de entradas do usuário
- Formatação de strings com f-strings
