# Flask CLI Generator

CLI desenvolvida em **Python** utilizando **Typer** para acelerar a criação de projetos e apps **Flask**, gerando automaticamente estrutura de pastas, arquivos essenciais e documentação inicial.

---

## 🚀 Objetivo

Esta CLI tem como objetivo **padronizar** e **automatizar** o bootstrap de aplicações Flask, evitando tarefas repetitivas como:

* Criação manual de pastas
* Arquivos base (`app.py`, `views.py`, etc.)
* Configuração inicial de documentação e deploy

É ideal para projetos pequenos, APIs REST, estudos ou como base para arquiteturas maiores.

---

## 🧰 Tecnologias Utilizadas

* Python 3.9+
* Flask
* Typer (CLI)
* Gunicorn (deploy)

---

## 📦 Instalação

Clone o repositório:

```bash
git clone <url-do-repositorio>
cd <nome-do-repositorio>
```

Crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\\Scripts\\activate     # Windows
```

Instale as dependências:

```bash
pip install typer flask
```

---

## ▶️ Como Usar

Execute a CLI pelo arquivo principal:

```bash
python main.py --help
```

Isso exibirá todos os comandos disponíveis.

---

## 🛠 Comandos Disponíveis

### 📥 `install-dependencies`

Instala automaticamente o Flask no ambiente atual.

```bash
python main.py install-dependencies
```

---

### 📄 `create-docs`

Cria a estrutura básica de documentação e arquivos auxiliares:

* `README.md`
* `.gitignore`
* `requirements.txt`
* `Procfile`

```bash
python main.py create-docs
```

Os arquivos são criados dentro do diretório `project/`.

---

### 🏗 `startproject <project_name>`

Cria um **novo projeto Flask** completo.

```bash
python main.py startproject myproject
```

Estrutura gerada:

```
project/
├── app.py
├── myproject/
│   ├── views.py
│   ├── models.py
│   ├── controller.py
│   └── settings.py
```

---

### 📦 `startapp <app_name>`

Cria um **novo app/módulo Flask**, ideal para dividir funcionalidades.

```bash
python main.py startapp auth
```

Estrutura gerada:

```
project/
├── auth/
│   ├── views.py
│   ├── models.py
│   └── controller.py
```

---

## 🧠 Organização e Conceitos

* **views.py** → rotas e endpoints (Blueprints)
* **controller.py** → regras de negócio
* **models.py** → modelos e persistência de dados
* **settings.py** → configurações do projeto

A CLI incentiva uma separação simples inspirada em **MVC**.

---

## 🚢 Deploy

O comando `create-docs` gera automaticamente um `Procfile` compatível com plataformas como:

* Heroku
* Railway
* Render

Conteúdo do Procfile:

```
web: gunicorn app:app
```

---

## 📌 Observações Importantes

* A CLI **não gerencia dependências automaticamente** além do Flask
* O `requirements.txt` é gerado a partir do ambiente atual
* Ideal evoluir para uso de `.env` e configurações por ambiente

---

## 🛣 Possíveis Evoluções

* Suporte a `.env`
* Templates Jinja
* Criação automática de testes
* Integração com Docker
* Opção de API-only

---

## 📄 Licença

Projeto livre para uso, estudo e modificação.
