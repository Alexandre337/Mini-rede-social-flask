from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

app = Flask(__name__)

app.config['SECRET_KEY'] = '29cecf8afd6176f06bb3f55472d490d1'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///comunidade.db'

database = SQLAlchemy(app)
bcrypt = Bcrypt(app) # cripitografar senha
login_manager = LoginManager(app) # para poder logar no nosso site. obs: instalar a extensão do flask login
login_manager.login_view = 'login'
login_manager.login_message = 'Somente para Usuarios Cadastrados em nosso site!'
login_manager.login_message_category = 'alert-info'


from comunidadeimpressionadora import routes
