# Documentação técnica — OrganizaFácil

## 1. Objetivo

O OrganizaFácil permite que estudantes registrem e acompanhem tarefas acadêmicas com título, descrição, data de entrega e status.

## 2. Tecnologias

- **HTML5:** estrutura das páginas e formulários.
- **CSS3:** apresentação visual responsiva.
- **JavaScript:** confirmação antes da exclusão e recursos nativos de validação dos formulários do navegador.
- **Python 3 e Flask:** rotas HTTP e processamento das operações.
- **SQLite:** armazenamento local dos registros.
- **Jinja2:** geração das páginas HTML a partir dos dados.

## 3. Rotas

| Método | Rota | Responsabilidade |
|---|---|---|
| GET | `/` | Exibir a lista de tarefas |
| POST | `/adicionar` | Validar e cadastrar tarefa |
| GET | `/editar/<id>` | Exibir formulário de edição |
| POST | `/editar/<id>` | Validar e salvar alterações |
| POST | `/excluir/<id>` | Excluir tarefa |
| POST | `/alternar-status/<id>` | Alternar entre Pendente e Concluída |

## 4. Dados

A tabela `tarefas` contém:

- `id`: identificador numérico, chave primária.
- `titulo`: título obrigatório.
- `descricao`: descrição obrigatória.
- `data_entrega`: data no formato ISO (`AAAA-MM-DD`).
- `status`: `Pendente` ou `Concluída`, com valor inicial `Pendente`.

A estrutura é criada automaticamente pela função `init_db()`.

## 5. Validações

O backend verifica se título e descrição não estão vazios e se a data pode ser interpretada como uma data válida. O banco também restringe os valores possíveis do status.

## 6. Fluxo básico

1. O estudante preenche o formulário no navegador.
2. O navegador envia os dados para uma rota Flask.
3. O backend valida os campos.
4. Os dados válidos são gravados ou atualizados no SQLite.
5. O usuário retorna à página principal e visualiza a lista atualizada.

## 7. Limites do escopo

O sistema não implementa login, filtros, notificações, calendário, integração com serviços externos ou outros recursos além dos requisitos definidos.
