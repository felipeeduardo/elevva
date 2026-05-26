# Elevva

Monorepo inicial da plataforma Elevva com:

- `backend`: API FastAPI com PostgreSQL, areas publica/privada e controle de acesso.
- `frontend`: aplicacao Next com area publica, login e area privada por perfil.

## Rodando com Docker

O `docker-compose.yml` do backend inicia a API e o PostgreSQL com volume
persistente. Os dados do cluster ficam em uma subpasta do volume, evitando
falhas de inicializacao quando a raiz do volume ja contiver arquivos auxiliares.

```bash
cd backend
docker compose up --build
```

A API sobe em `http://localhost:8000` e o PostgreSQL em `localhost:5432`.

## Rodando o backend localmente

```bash
cd backend
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
venv/bin/uvicorn app.main:app --reload
```

Sem a variavel `DATABASE_URL`, o desenvolvimento local continua usando SQLite.
Para utilizar o PostgreSQL fora do Docker, configure:

```bash
export DATABASE_URL=postgresql+psycopg://elevva:elevva@localhost:5432/elevva
```

## Rodando o frontend

```bash
cd frontend
npm install
npm run dev
```

O Next sobe em `http://localhost:3000`.

## Contas demo

- Administrativo: `admin@elevva.com` / `admin123`
- Gestao: `gestao@elevva.com` / `gestao123`
- Cliente: `cliente@elevva.com` / `cliente123`

## Rotas principais

- Publica: `/`
- Login: `/login`
- Privada: `/dashboard`
- Administrativo: `/admin`
- Gestao: `/gestao`
- Cliente: `/cliente`
- Clientes: `/clientes`

## API de acesso

- `POST /public/auth/login`: autenticacao inicial.
- `GET /admin/users`: usuarios cadastrados.
- `GET /admin/roles`: perfis e permissoes vinculadas.
- `GET /admin/permissions`: catalogo de permissoes.
- `PUT /admin/users/{id}/role`: atribuicao do perfil principal.
- `POST /private/clients`: cadastro de cliente e usuario de acesso.
- `GET /private/clients`: carteira de clientes.
- `GET /private/clients/by-user/{id}`: cliente vinculado ao usuario logado.
- `GET /private/clients/{id}/events`: calendario editorial do cliente.
- `POST /private/clients/{id}/events`: evento enviado para aprovacao.
- `PUT /private/events/{id}/approval`: aprovacao ou rejeicao do evento.

## Tabelas de usuarios

- `users`: usuarios cadastrados e perfil principal compatível com a interface.
- `roles`: perfis administrativo, gestao e cliente.
- `permissions`: capacidades controladas pelo sistema.
- `user_roles`: vinculo entre usuarios e perfis.
- `role_permissions`: vinculo entre perfis e permissoes.
- `clients`: cadastro da empresa cliente vinculado ao usuario de acesso.
- `calendar_events`: eventos planejados no calendario e seu estado de aprovacao.
