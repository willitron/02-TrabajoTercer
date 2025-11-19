from database import db
from werkzeug.security import generate_password_hash, check_password_hash

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    rol = db.Column(db.String(20), nullable=False)
    
    def __init__(self, username, password, rol):
        self.username = username
        self.password = generate_password_hash(password)
        self.rol = rol
    
    def verificar_password(self, password):
        return check_password_hash(self.password, password)
    
    def __repr__(self):
        return f'<Usuario {self.username}>'