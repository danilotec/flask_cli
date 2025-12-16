def get_app(project_name: str) -> str:
    return f'''
from flask import Flask
from {project_name}.views import main_route


app = Flask(__name__)
app.register_blueprint(main_route)


def main_aplication():
    app.run()

if __name__ == '__main__':
    main_aplication()
'''


def get_app_view(app_name: str) -> str:
    wellcome = {'wellcome': f'wellcome to app {app_name} route api'}
    return f'''
"""This is a views file!"""
from flask import Blueprint

auth_route = Blueprint({app_name}, __name__, url_prefix='/{app_name}')

@auth_route.route('/')
def wellcome():
    return {wellcome}
    
'''