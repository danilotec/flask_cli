import os
import subprocess

def create_file(dir_name: str, name_file: str, text_comment: str) -> None:
    with open(os.path.join(dir_name, name_file), 'w', encoding='utf-8') as file:
        file.write(text_comment)

def get_procfile() -> str:
    return 'web: gunicorn app:app'

def get_requirements() -> str:
    result = subprocess.run(
        ['python3', '-m', 'pip', 'freeze', '>', 'requirements.txt'],
        capture_output=True,
        text=True, check=False
    )
    return result.stdout

def get_readme():
    return '''
# Flask Application

Este projeto foi gerado automaticamente por uma **CLI** para criação de 
aplicações **Flask**, com uma estrutura simples e organizada para acelerar 
o início do desenvolvimento.

## 📦 Estrutura do Projeto

```
project/
├── app.py
├── <project_name>/
│   ├── views.py
│   ├── models.py
│   ├── controller.py
│   └── settings.py
```

Quando um novo *app* é criado com a CLI, a estrutura é semelhante:

```
project/
├── <app_name>/
│   ├── views.py
│   ├── models.py
│   └── controller.py
```

## 🚀 Tecnologias Utilizadas

* Python 3.x
* Flask

## ⚙️ Pré-requisitos

* Python 3.9+
* Ambiente virtual (recomendado)

## 🔧 Instalação

1. Clone o repositório:

```bash
git clone <url-do-repositorio>
cd project
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\\Scripts\\activate     # Windows
```

3. Instale as dependências:

```bash
pip install flask
```

## ▶️ Executando a Aplicação

A aplicação principal é iniciada pelo arquivo `app.py`:

```bash
python app.py
```

Por padrão, o servidor Flask estará disponível em:

```
http://127.0.0.1:5000
```

## 🧠 Organização dos Arquivos

* **app.py**

  * Arquivo principal da aplicação Flask
  * Registra os blueprints

* **views.py**

  * Define as rotas e endpoints

* **models.py**

  * Define os modelos de dados

* **controller.py**

  * Contém a lógica de negócio

* **settings.py**

  * Configurações da aplicação

## 🛠 CLI Disponível

A CLI fornece comandos para acelerar o desenvolvimento:

### Criar um novo projeto

```bash
startproject <project_name>
```

### Criar um novo app

```bash
startapp <app_name>
```

## 📌 Observações

* Este README é genérico e pode ser adaptado conforme a evolução do projeto
* Recomenda-se adicionar `.env`, testes automatizados e configurações de produção

## 📄 Licença

Este projeto é livre para uso e modificação.
    
'''

def get_gitignore() -> str:
    return '''
# Python virtual environment
venv/
env/
.venv/
env__/

# Python cache files
__pycache__/
*.pyc
*.pyd
*.pyo

# Environment variables and sensitive files
.env
.flaskenv
instance/
*.sqlite3 # commonly used for local development databases

# Build artifacts and packaging
dist/
build/
*.egg-info/

# Operating System and Editor Files (optional, but recommended)
.DS_Store # macOS
Thumbs.db # Windows
.idea/ # JetBrains IDEs
.vscode/ # VS Code

'''

