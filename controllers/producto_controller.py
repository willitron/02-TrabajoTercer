from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.producto_model import Producto
from database import db

producto_bp = Blueprint('producto', __name__, url_prefix='/productos')

@producto_bp.route('/')
def index():
    productos = Producto.query.all()
    return render_template('producto/index.html', productos=productos)

@producto_bp.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        precio = float(request.form['precio'])
        stock = int(request.form['stock'])
        
        nuevo_producto = Producto(descripcion=descripcion, precio=precio, stock=stock)
        db.session.add(nuevo_producto)
        db.session.commit()
        
        flash('Producto creado exitosamente', 'success')
        return redirect(url_for('producto.index'))
    
    return render_template('producto/form.html')

@producto_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    producto = Producto.query.get_or_404(id)
    
    if request.method == 'POST':
        producto.descripcion = request.form['descripcion']
        producto.precio = float(request.form['precio'])
        producto.stock = int(request.form['stock'])
        
        db.session.commit()
        flash('Producto actualizado exitosamente', 'success')
        return redirect(url_for('producto.index'))
    
    return render_template('producto/form.html', producto=producto)

@producto_bp.route('/delete/<int:id>')
def delete(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    flash('Producto eliminado exitosamente', 'success')
    return redirect(url_for('producto.index'))