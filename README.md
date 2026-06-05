<div align="center">
  <h1>Fintrack Pro</h1>
  <p><strong>Sistema de gerenciamento financeiro pessoal</strong></p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white" alt="Python 3.13">
    <img src="https://img.shields.io/badge/Django-6.0-092E20?logo=django&logoColor=white" alt="Django 6.0">
    <img src="https://img.shields.io/badge/PostgreSQL-18-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL 18">
    <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker">
  </p>
</div>

---

## Sobre o Projeto

**Fintrack Pro** é um sistema web para gerenciamento de finanças pessoais, desenvolvido como segundo projeto de aprendizado em Django. O objetivo foi explorar ao máximo o **core do Django** — ORM, autenticação, formulários, admin, templates, signals, middlewares e Class-Based Views — antes de evoluir para projetos com Django REST Framework e React.

### Funcionalidades

- **Autenticação** — Cadastro, login e logout com email como identificador principal
- **Contas financeiras** — Criação automática de conta ao registrar usuário, via signals
- **Transações** — Registro de créditos e débitos com validação de saldo insuficiente
- **Dashboard** — Saldo consolidado e histórico das últimas 10 transações
- **Admin Django** — Interface administrativa completa com inlines e autocomplete
- **Middleware de auditoria** — Log de todas as requisições no terminal do servidor

### Tecnologias

| Camada | Tecnologia |
|--------|-----------|
| Backend | Django 6.0.6 |
| Frontend | HTML5, CSS3, Django Templates |
| Banco de Dados | PostgreSQL 18 |
| Autenticação | Django Auth + Custom User Model |
| Containerização | Docker + Docker Compose |
| Gerenciamento | pip + uv |

---

## Modelagem de Dados

```mermaid
erDiagram
    User ||--o{ Account : "possui"
    Account ||--o{ Transaction : "contém"

    User {
        uuid id PK
        string email UK
        string username
        string password
        string first_name
        string last_name
        boolean is_active
        datetime date_joined
    }

    Account {
        uuid id PK
        uuid user FK
        string name
        decimal value
    }

    Transaction {
        uuid id PK
        uuid account FK
        enum type "CREDIT | DEBIT"
        decimal amount
        datetime created_at
    }
```

### User

Modelo de usuário customizado que substitui o `username` pelo `email` como campo de autenticação principal (`USERNAME_FIELD = 'email'`). Usa UUID como primary key para evitar enumeração de usuários. Herda do `AbstractUser` do Django, mantendo compatibilidade com o sistema de permissões.

### Account

Representa uma conta financeira (ex: "Conta inicial"). Cada usuário recebe uma conta automaticamente ao se cadastrar via signal `auto_create_account`. O saldo é atualizado automaticamente a cada transação.

### Transaction

Registra movimentações de crédito ou débito vinculadas a uma conta. Validações no formulário impedem valores negativos e débitos com saldo insuficiente. O saldo da conta é atualizado via signal `update_account_balance` usando `F()` expressions para evitar race conditions.

---

## Fluxo do Sistema

```mermaid
flowchart LR
    A[Usuário acessa /users/register] --> B{Cadastro}
    B --> C[Conta criada via signal]
    C --> D[Dashboard com saldo]
    D --> E[Nova transação]
    E --> F{Valida saldo}
    F -->|OK| G[Saldo atualizado via signal]
    F -->|Erro| H[Mensagem de erro]
```

---

## Como Executar

### Com Docker (recomendado)

```bash
git clone https://github.com/seu-usuario/fintrack-pro.git
cd fintrack-pro

# Configure o .env (use .env.example como template)
docker compose up -d

# Acesse: http://localhost:8080
# Admin:  http://localhost:8080/admin/
```

### Sem Docker

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Variáveis de Ambiente

```env
DJANGO_SECRET_KEY=sua-chave-secreta
DJANGO_DEBUG=True

POSTGRES_USER=fintrack-admin
POSTGRES_DB=fintrack-main
POSTGRES_PASSWORD=sua-senha
POSTGRES_HOST=db       # "localhost" sem Docker
POSTGRES_PORT=5432
```

---

## Estrutura do Projeto

```
fintrack-pro/
├── bank/                      # App financeiro
│   ├── admin.py               # Admin com inlines e TransactionForm
│   ├── apps.py                # Registro de signals no ready()
│   ├── forms.py               # TransactionForm com validações
│   ├── models.py              # Account e Transaction
│   ├── signals.py             # auto_create_account e update_account_balance
│   ├── templates/bank/        # dashboard.html, transactionForm.html
│   ├── urls.py                # Rotas do módulo financeiro
│   └── views.py               # DashboardView e TransactionCreateView
├── core/                      # Configuração central
│   ├── middlewares.py          # AuditLogMiddleware
│   ├── settings.py            # Config com PostgreSQL e AUTH_USER_MODEL
│   └── urls.py                # Inclusão das rotas dos apps
├── users/                     # App de autenticação
│   ├── admin.py               # UserAdmin com forms customizados
│   ├── forms.py               # CustomUserCreationForm e CustomUserChangeForm
│   ├── models.py              # User (AbstractUser + UUID + email unique)
│   ├── templates/users/       # userLogin.html, userRegister.html
│   ├── urls.py                # Rotas de autenticação
│   └── views.py               # UserRegisterView, UserLoginView, UserLogoutView
├── templates/                 # Template base (base.html)
├── static/                    # CSS global (globals.css)
├── compose.yml                # Docker Compose (Django + PostgreSQL)
└── Dockerfile                 # Imagem Docker baseada em python:3.13-slim
```

---

## Admin Django

A interface administrativa em `/admin/` oferece:

- **Usuários** — CRUD com busca por username/email, filtros por status
- **Contas** — Gerenciamento com autocomplete de usuário e transações em inline
- **Transações** — Listagem com filtro por tipo, reaproveita TransactionForm

---

## Middleware de Auditoria

O `AuditLogMiddleware` intercepta todas as requisições e exibe no terminal:

```
[AUDITORIA] Usuário admin@email.com fez uma requisição POST na rota /bank/transactions/create/ - Status Code 302
```

---

## Conceitos Praticados

- Custom User Model com USERNAME_FIELD = 'email'
- UUID como primary key
- Class-Based Views (CreateView, TemplateView, LoginView)
- UserPassesTestMixin e LoginRequiredMixin
- Django Signals (post_save para criação de conta e atualização de saldo)
- F() expressions para evitar race conditions
- ModelForm com validação cruzada (clean) e por campo (clean_<field>)
- Django Admin com inlines, autocomplete, search, filters e form customizado
- Template inheritance com blocks e includes
- Messages Framework para feedback ao usuário
- Middleware customizado
- Django ORM com select_related, filter, order_by
- Docker Compose com PostgreSQL e healthcheck
- Configuração segura com python-decouple

---

## Licença

Este projeto está sob a licença MIT.

---

<div align="center">
  <p>Desenvolvido como parte do portfólio de aprendizado em Django</p>
  <p>
    <a href="https://github.com/gabryel-barboza">GitHub</a> •
    <a href="https://www.linkedin.com/in/gabryel-barboza-nunes-35a9a6311/">LinkedIn</a>
  </p>
</div>
