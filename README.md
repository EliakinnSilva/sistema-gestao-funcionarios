# Sistema de Gestão de Funcionários

O Sistema de Gestão de Funcionários é uma aplicação desenvolvida em Python que permite cadastrar, consultar, atualizar e excluir informações de funcionários em um ambiente corporativo.

## Funcionalidades

- **Cadastro de Funcionário**: Permite o cadastro de novos funcionários com informações como nome, função, horário de trabalho, etc.
- **Consulta de Funcionário**: Permite consultar funcionários por nome ou matrícula.
- **Atualização de Dados**: Permite atualizar informações de funcionários existentes, como função e horário de trabalho.
- **Exclusão de Funcionário**: Permite remover funcionários do sistema.
- **Consulta de Todos os Funcionários**: Permite visualizar todos os funcionários cadastrados no sistema.
- **Dashboard / Gerar dados de exemplo**: Gera 50 funcionários de exemplo e salva em `funcionarios_com_status.xlsx` na pasta do projeto.

## Como rodar

```bash
python -m venv venv
source venv/bin/activate  # no Windows: venv\Scripts\activate
pip install -r requirements.txt
python criar_banco.py
python app.py
```

O banco `funcionarios.db` é criado na primeira execução e não vai para o git.

## Tecnologias Utilizadas

- Python
- SQLite
- tkinter (para interface gráfica)
- pandas e openpyxl (para o gerador de dados de exemplo)

## Estrutura do Projeto

- `app.py`: Contém o menu principal e integra as funcionalidades.
- `cadastro_funcionarios.py`: Funcionalidade de cadastro de funcionários.
- `consulta_funcionarios.py`: Funcionalidade de consulta de funcionários.
- `consulta_todos_funcionarios.py`: Funcionalidade de consulta de todos os funcionários.
- `atualizar_funcionarios.py`: Funcionalidade de atualização de dados de funcionários.
- `deletar_funcionarios.py`: Funcionalidade de exclusão de funcionários.
- `criar_banco.py`: Cria o banco de dados SQLite e a tabela `funcionarios`.
- `dashboard.py`: Gera dados de exemplo e salva em Excel.
- `funcionarios.db`: Arquivo de banco de dados SQLite para armazenar informações dos funcionários (criado localmente, não versionado).
- `requirements.txt`: Lista de dependências Python necessárias para o projeto.

## Notas de Implementação

- A interface gráfica foi desenvolvida utilizando o módulo tkinter do Python para facilitar a interação do usuário.
- O banco de dados SQLite foi escolhido pela sua simplicidade e facilidade de integração com Python.
- A tabela `funcionários` usa `MATRICULA INTEGER PRIMARY KEY AUTOINCREMENT` como chave.

## Autor

- Eliakinn Enoque ([LinkedIn](https://www.linkedin.com/in/eliakinnenoque/))

## Contato

- Email: eliakinnenoque@gmail.com

## Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.
