from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.venta_model import Venta
from models.cliente_model import Cliente
from models.producto_model import Producto
from database import db

venta_bp = Blueprint('venta', __name__, url_prefix='/ventas')

@venta_bp.route('/')
def index():
    ventas = Venta.query.all()
    return render_template('venta/index.html', ventas=ventas)

@venta_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        cliente_id = int(request.form['cliente_id'])
        producto_id = int(request.form['producto_id'])
        cantidad = int(request.form['cantidad'])
        
        # Verificar stock
        producto = Producto.query.get(producto_id)
        if producto.stock < cantidad:
            flash('Stock insuficiente', 'error')
            clientes = Cliente.query.all()
            productos = Producto.query.all()
            return render_template('venta/create.html', clientes=clientes, productos=productos)
        
        nueva_venta = Venta(cliente_id=cliente_id, producto_id=producto_id, cantidad=cantidad)
        
        # Actualizar stock
        producto.stock -= cantidad
        
        db.session.add(nueva_venta)
        db.session.commit()
        
        flash('Venta registrada exitosamente', 'success')
        return redirect(url_for('venta.index'))
    
    clientes = Cliente.query.all()
    productos = Producto.query.all()
    return render_template('venta/create.html', clientes=clientes, productos=productos)

@venta_bp.route('/delete/<int:id>')
def delete(id):
    venta = Venta.query.get_or_404(id)
    
    # Restaurar stock
    producto = Producto.query.get(venta.producto_id)
    producto.stock += venta.cantidad
    
    db.session.delete(venta)
    db.session.commit()
    flash('Venta eliminada exitosamente', 'success')
    return redirect(url_for('venta.index'))