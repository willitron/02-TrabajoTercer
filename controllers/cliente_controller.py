from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.cliente_model import Cliente
from database import db

cliente_bp = Blueprint('cliente', __name__, url_prefix='/clientes')

@cliente_bp.route('/')
def index():
    clientes = Cliente.query.all()
    return render_template('cliente/index.html', clientes=clientes)

@cliente_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        
        nuevo_cliente = Cliente(nombre=nombre, email=email, telefono=telefono)
        db.session.add(nuevo_cliente)
        db.session.commit()
        
        flash('Cliente creado exitosamente', 'success')
        return redirect(url_for('cliente.index'))
    
    return render_template('cliente/create.html')

@cliente_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cliente = Cliente.query.get_or_404(id)
    
    if request.method == 'POST':
        cliente.nombre = request.form['nombre']
        cliente.email = request.form['email']
        cliente.telefono = request.form['telefono']
        
        db.session.commit()
        flash('Cliente actualizado exitosamente', 'success')
        return redirect(url_for('cliente.index'))
    
    return render_template('cliente/edit.html', cliente=cliente)

@cliente_bp.route('/delete/<int:id>')
def delete(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    flash('Cliente eliminado exitosamente', 'success')
    return redirect(url_for('cliente.index'))