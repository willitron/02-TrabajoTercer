from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.usuario_model import Usuario
from database import db

usuario_bp = Blueprint('usuario', __name__, url_prefix='/usuarios')

@usuario_bp.route('/')
def index():
    usuarios = Usuario.query.all()
    return render_template('usuario/index.html', usuarios=usuarios)

@usuario_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        rol = request.form['rol']
        
        nuevo_usuario = Usuario(username=username, password=password, rol=rol)
        db.session.add(nuevo_usuario)
        db.session.commit()
        
        flash('Usuario creado exitosamente', 'success')
        return redirect(url_for('usuario.index'))
    
    return render_template('usuario/create.html')

@usuario_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    usuario = Usuario.query.get_or_404(id)
    
    if request.method == 'POST':
        usuario.username = request.form['username']
        if request.form['password']:
            from werkzeug.security import generate_password_hash
            usuario.password = generate_password_hash(request.form['password'])
        usuario.rol = request.form['rol']
        
        db.session.commit()
        flash('Usuario actualizado exitosamente', 'success')
        return redirect(url_for('usuario.index'))
    
    return render_template('usuario/edit.html', usuario=usuario)

@usuario_bp.route('/delete/<int:id>')
def delete(id):
    usuario = Usuario.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    flash('Usuario eliminado exitosamente', 'success')
    return redirect(url_for('usuario.index'))