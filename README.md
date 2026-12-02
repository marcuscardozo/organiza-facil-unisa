# OrganizaFácil

Aplicação WEB simples para gerenciamento de tarefas acadêmicas, desenvolvida com HTML5, CSS3, JavaScript básico (validação nativa e confirmação de exclusão), Python/Flask e SQLite.

## Funcionalidades

- Cadastrar tarefa com título, descrição e data de entrega.
- Listar tarefas cadastradas.
- Editar uma tarefa.
- Excluir uma tarefa.
- Alternar o status entre **Pendente** e **Concluída**.

## Requisitos

- Python 3.10 ou superior.
- pip.

## Instalação e execução

1. Extraia o ZIP e abra a pasta `organizafacil` no terminal.
2. (Opcional, recomendado) Crie e ative um ambiente virtual:

   **Windows**
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **Linux/macOS**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicie a aplicação:
   ```bash
   python app.py
   ```
5. Acesse `http://127.0.0.1:5000` no navegador.

O arquivo `tarefas.db` é criado automaticamente na primeira execução, na pasta do projeto.

## Estrutura de pastas

```text
organizafacil/
├── app.py
├── requirements.txt
├── README.md
├── DOCUMENTACAO_TECNICA.md
├── RELATORIO_TESTES.md
├── templates/
│   ├── base.html
│   ├── index.html
│   └── editar.html
└── static/
    └── css/
        └── style.css
```

## Arquitetura resumida

A aplicação utiliza uma arquitetura cliente-servidor simples com Flask:

- **Apresentação:** templates HTML renderizados pelo Jinja2 e estilizados com CSS.
- **Lógica da aplicação:** rotas Flask recebem formulários, validam os campos e executam as operações.
- **Persistência:** SQLite armazena as tarefas em uma tabela chamada `tarefas`.

As consultas ao banco utilizam parâmetros (`?`) para separar os dados recebidos do comando SQL.

## Testes

Os testes automatizados estão em `test_app.py`. Execute-os com:

```bash
python -m unittest -v
```

Consulte `RELATORIO_TESTES.md` para os resultados da execução realizada durante a montagem deste pacote.

## Observações

- A aplicação é destinada a execução local/demonstração acadêmica.
- Não possui autenticação, integração externa ou publicação em servidor.
- Para uma implantação pública, seria necessário revisar configurações de segurança e execução.
