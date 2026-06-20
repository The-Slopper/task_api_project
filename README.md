# py-taskapi

Pequena API de tarefas em Flask + SQLite. Permite registrar usuários,
autenticar e gerenciar tarefas pessoais.

## Rodando

```bash
pip install flask
python app.py
```

## Endpoints

- `POST /register` — cria usuário (`username`, `password`)
- `POST /login` — retorna token
- `GET /tasks` — lista tarefas do usuário (suporta `?status=`)
- `GET /tasks/<id>` — detalhe de uma tarefa
- `POST /tasks` — cria tarefa
