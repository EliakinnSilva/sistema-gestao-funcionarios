import os
import random

import pandas as pd
import tkinter as tk
from tkinter import messagebox

# Listas de exemplo
nomes = ["João da Silva", "Maria Oliveira", "Pedro Santos", "Ana Costa", "Carlos Souza",
         "Fernanda Lima", "Lucas Almeida", "Mariana Rocha", "José Pereira", "Patrícia Martins",
         "Ricardo Mendes", "Beatriz Gonçalves", "Paulo Ramos", "Camila Santos", "Tiago Ferreira",
         "Bruna Carvalho", "Renato Oliveira", "Juliana Araújo", "Gustavo Fernandes", "Carolina Freitas",
         "Roberto Lima", "Aline Souza", "André Silva", "Larissa Castro", "Felipe Rodrigues",
         "Vanessa Melo", "Eduardo Pinto", "Sabrina Santos", "Diego Almeida", "Letícia Costa",
         "Marcelo Barbosa", "Tatiana Lima", "Gabriel Sousa", "Renata Gomes", "Alexandre Silva",
         "Natália Monteiro", "Fábio Nogueira", "Verônica Pereira", "Bruno Almeida", "Clara Santos",
         "Rafael Ribeiro", "Bianca Costa", "Rogério Carvalho", "Fernanda Sousa", "Daniel Almeida",
         "Sofia Martins", "Victor Oliveira", "Luciana Santos", "Samuel Costa", "Gabriela Souza"]
funcoes = ["Administrador", "Vendedor", "TI", "Gerente", "Analista", "Atendente", "Supervisor", "Auxiliar"]
horarios = ["08:00 - 17:00", "09:00 - 18:00", "10:00 - 19:00", "12:00 - 21:00"]
presenca = ["Presente", "Faltou"]
status = ["Ativo", "De Férias", "De Licença", "Demitido"]


def gerar_dados():
    """Gera um DataFrame com 50 funcionários de exemplo."""
    data_filled = {
        "MATRICULA": range(1, 51),
        "Nome": nomes,
        "Função": [random.choice(funcoes) for _ in range(50)],
        "Horário": [random.choice(horarios) for _ in range(50)],
        "Presente ou Faltou": [random.choice(presenca) for _ in range(50)],
        "Status": [random.choice(status) for _ in range(50)]
    }
    return pd.DataFrame(data_filled)


def gerar_e_salvar_dados():
    """Gera os dados de exemplo e salva funcionarios_com_status.xlsx na pasta do projeto."""
    df_filled = gerar_dados()
    project_root = os.path.dirname(os.path.abspath(__file__))
    file_path_filled = os.path.join(project_root, "funcionarios_com_status.xlsx")
    df_filled.to_excel(file_path_filled, index=False)
    messagebox.showinfo("Sucesso", f"Arquivo salvo como {file_path_filled}")
    print(f"Arquivo salvo em: {file_path_filled}")
    return file_path_filled


def criar_interface():
    """Abre a janela do gerador de dados de exemplo."""
    root = tk.Tk()
    root.title("Gerador de Dados de Funcionários")
    root.geometry("300x300")

    button = tk.Button(root, text="Gerar e Salvar Dados", command=gerar_e_salvar_dados)
    button.pack(pady=20)

    root.mainloop()


if __name__ == "__main__":
    criar_interface()
