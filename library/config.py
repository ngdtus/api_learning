import os
from dotenv import load_dotenv

load_dotenv()



SECRET_KEY = os.environ.get('KEY')
SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(os.path.abspath(os.path.dirname(__file__)), "library.db")
SQLALCHEMY_TRACK_MODIFICATIONS = False
