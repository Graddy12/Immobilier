import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    MODEL_PATH = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'random_forest_model.pkl')
