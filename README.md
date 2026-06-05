<div align="center">
  <h1>💰 Fintrack Pro</h1>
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

**Fintrack Pro** é um sistema web para gerenciamento de finanças pessoais, desenvolvido como projeto de aprendizado em Django puro. O objetivo foi explorar ao máximo o **core do Django** — ORM, sistema de autenticação, formulários, admin personalizado, templates, signals, validações — antes de evoluir para projetos mais avançados com Django REST Framework e React.

### Funcionalidades

- **Autenticação completa** — Cadastro, login, logout e recuperação de senha
- **Gerenciamento de usuários** — Perfil personalizado com email como identificador principal
- **Contas financeiras** — Criação, edição e exclusão de contas com saldo em tempo real
- **Transações** — Registro de créditos e débitos com atualização automática do saldo
- **Dashboard** — Visão geral do saldo total, últimas transações e resumo financeiro
- **Interface responsiva** — Frontend amigável e adaptável a dispositivos móveis

### Tecnologias

| Camada | Tecnologia |
|--------|-----------|
| Backend | Django 6.0.6 |
| Frontend | HTML5, CSS3, Django Templates |
| Banco de Dados | PostgreSQL 18 |
| Autenticação | Django Auth + Custom User Model |
| Containerização | Docker + Docker Compose |
| Gerenciamento de dependências | pip + uv |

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

### User (Usuário)

Modelo de usuário customizado que substitui o `username` pelo `email` como campo de autenticação principal (`USERNAME_FIELD = 'email'`). Herda todas as funcionalidades do `AbstractUser` do Django, garantindo compatibilidade total com o sistema de permissões e grupos.

### Account (Conta)

Representa uma conta financeira do usuário (ex: "Carteira", "Conta Corrente", "Poupança"). Cada conta mantém um saldo (`value`) que é atualizado automaticamente conforme as transações são registradas.

### Transaction (Transação)

Registra movimentações financeiras de crédito ou débito vinculadas a uma conta. Inclui validações para impedir saldo negativo em débitos e é integrada via `TransactionInline` no admin para visualização direta nas contas.

---

## Layout do Sistema

### Autenticação

- **Tela de Login** — Formulário com autenticação por email e senha
- **Tela de Cadastro** — Registro de novos usuários com validações em tempo real
- **Recuperação de Senha** — Fluxo completo de redefinição via email
- **Proteção de Rotas** — Redirecionamento automático para login em páginas restritas

### Dashboard

- **Visão Geral** — Cards com saldo total, receitas do mês e despesas do mês
- **Últimas Transações** — Lista das transações mais recentes
- **Gráfico de Gastos** — Distribuição de despesas por conta
- **Acesso Rápido** — Botões para nova transação e nova conta

### Contas

- **Listagem** — Todas as contas do usuário com saldo atualizado
- **Criação/Edição** — Formulário para gerenciar contas
- **Exclusão** — Remoção com confirmação e proteção de integridade

### Transações

- **Histórico Completo** — Lista paginada de todas as transações
- **Filtros** — Por tipo (crédito/débito), conta e período
- **Registro** — Formulário com validação de saldo disponível
- **Atualização Automática** — Saldo da conta é recalculado a cada transação

---

## Como Executar

### Pré-requisitos

- [Docker](https://docs.docker.com/get-docker/) + [Docker Compose](https://docs.docker.com/compose/install/)
- ou Python 3.13 + PostgreSQL (para execução local)

### Com Docker (recomendado)

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/fintrack-pro.git
cd fintrack-pro

# Configure as variáveis de ambiente
cp .env.example .env
# Edite o .env com suas configurações

# Inicie os containers
docker compose up -d

# Acesse a aplicação
# http://localhost:8080
```

### Sem Docker

```bash
# Clone e configure o ambiente
git clone https://github.com/seu-usuario/fintrack-pro.git
cd fintrack-pro

# Crie o virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Instale as dependências
pip install -r requirements.txt

# Configure o banco PostgreSQL e ajuste o .env

# Execute as migrações
python manage.py migrate

# Inicie o servidor
python manage.py runserver
```

### Variáveis de Ambiente

```env
# Django
DJANGO_SECRET_KEY=sua-chave-secreta-aqui
DJANGO_DEBUG=True

# PostgreSQL
POSTGRES_USER=fintrack-admin
POSTGRES_DB=fintrack-main
POSTGRES_PASSWORD=sua-senha-aqui
POSTGRES_HOST=localhost    # ou "db" com Docker
POSTGRES_PORT=5432
```

---

## Estrutura do Projeto

```
fintrack-pro/
├── bank/                  # App de contas e transações
│   ├── admin.py           # Configuração do admin
│   ├── forms.py           # Formulários com validações
│   ├── models.py          # Account e Transaction
│   ├── templates/         # Templates do app bank
│   ├── urls.py            # Rotas do app bank
│   └── views.py           # Views do app bank
├── core/                  # Configuração central do Django
│   ├── settings.py        # Configurações do projeto
│   ├── urls.py            # Rotas principais
│   └── wsgi.py / asgi.py
├── users/                 # App de autenticação e usuários
│   ├── admin.py           # Admin personalizado do User
│   ├── models.py          # Custom User Model
│   ├── templates/         # Templates de auth
│   ├── urls.py            # Rotas de autenticação
│   └── views.py           # Views de auth
├── static/                # Arquivos estáticos (CSS, JS, imagens)
├── templates/             # Templates globais (base.html)
├── media/                 # Uploads de usuários
├── compose.yml            # Orquestração Docker
├── Dockerfile             # Imagem da aplicação
├── start.sh               # Script de inicialização
└── requirements.txt       # Dependências Python
```

---

## Admin Django

O projeto conta com uma interface administrativa completa em `/admin/`:

- **Usuários** — CRUD completo, busca por nome/email, filtros por status
- **Contas** — Gerenciamento com autocomplete de usuário e transações em linha (inline)
- **Transações** — Listagem com filtros por tipo, busca por conta, edição rápida

---

## Objetivo de Aprendizado

Este é o **segundo projeto da minha jornada Django**, focado em dominar o core do framework antes de partir para tecnologias mais avançadas. Conceitos praticados:

- ✅ Custom User Model com autenticação por email
- ✅ Relacionamentos ForeignKey e choices
- ✅ Django Admin personalizado (inlines, autocomplete, search, filters)
- ✅ Django Forms com validação customizada
- ✅ Sistema de templates com herança e partials
- ✅ Autenticação e autorização
- ✅ ORM avançado (select_related, aggregate)
- ✅ Docker e Docker Compose para desenvolvimento
- ✅ PostgreSQL como banco de produção
- ✅ Signals para atualização automática de saldos
- ✅ Testes com unittest do Django
- ✅ Messages framework para feedback ao usuário
- ✅ Class-Based Views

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
