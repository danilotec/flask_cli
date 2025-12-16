import typer
import os
import subprocess
from utils import (
    create_file, get_requirements,
    get_gitignore, get_app, 
    get_main_view, get_app_view,
    get_procfile, get_readme
    )

app = typer.Typer()

@app.command()
def install_dependencies():
    result = subprocess.run(
        ["python3", "-m", "pip", "install", "flask"],
        capture_output=True, 
        text=True, check=False
        )
    print('Instalando flask...')
    if result.returncode == 0:
        print('flask instalado!')

@app.command()
def create_docs():
    base_dir = 'project'
    try:
        os.mkdir('project')
    except FileExistsError as e:
        print('Diretório já existe!')

    create_file(base_dir, 'readme.md', get_readme())
    create_file(base_dir, '.gitignore', get_gitignore())    
    create_file(base_dir, 'requirements.txt', get_requirements())
    create_file(base_dir, 'Procfile', get_procfile())
    print('Docs DONE!')    

@app.command()
def startproject(project_name: str):
    base_dir = f'project/{project_name}'
    try:
        os.makedirs(base_dir)
    except FileExistsError:
        print(f'Diretório: {project_name} já existente!')
    create_file('project', 'app.py', get_app(project_name))
    create_file(base_dir, 'views.py', get_main_view())
    create_file(base_dir, 'settings.py', 'This is a settings file!')
    create_file(base_dir, 'models.py', 'This is a models file!')
    create_file(base_dir, 'controller.py', 'This is a controller file!')
    print(f'Project {project_name} DONE!')

@app.command()
def startapp(app_name: str):
    base_dir = f'project/{app_name}'
    try:
        os.makedirs(base_dir)
    except FileExistsError:
        print(f'Diretório: {app_name} já existente!')
    create_file(base_dir, 'views.py', get_app_view(app_name))
    create_file(base_dir, 'models.py', 'This is a models file!')
    create_file(base_dir, 'controller.py', 'This is a controller file!')
    print(f'App {app_name} DONE!')

if __name__ == "__main__":
    app()
