def get_main_view() -> str:
    return '''
"""This is a views file!"""
from flask import Blueprint

main_route = Blueprint('main', __name__)

@main_route.route('/')
def wellcome():
    return {'wellcome': 'wellcome to main route api'}

'''
