import os

from flask import Flask

from config import UPLOAD_FOLDER

app = Flask(__name__)
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
