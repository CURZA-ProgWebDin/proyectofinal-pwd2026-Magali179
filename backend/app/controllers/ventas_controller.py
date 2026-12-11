

from flask import jsonify, Response # transformar respuesta python en JSON y generar respuesta HTTP
# response: idicar el tipo de rspuesta http que devuelve el metodo
from app.controllers import Controller #heredar la clase base que usan los controllers
from app.models import db #accedeser a sqlalchemy y la sesion de la db
from app.models.venta import Venta #crear la cabecera de la venta
from app.models.movimientos_stock import MovimientoStock
from app.models.producto import Producto
from app.models.detalle_venta import DetalleVenta
from decimal import Decimal
from sqlalchemy.exc import SQLAlchemyError




class VentasController(Controller):

   
    @staticmethod
    def get_all() -> tuple[Response, int]:
        ventas_list = db.session.execute(
            db.select(Venta).order_by(db.desc(Venta.id))
        ).scalars().all()

        ventas_to_dict = [
            venta.to_dict() for venta in ventas_list
        ]

        return jsonify(ventas_to_dict), 200

    @staticmethod
    def show(id: int) -> tuple[Response, int]:
        venta = db.session.get(Venta, id)

        if venta is None:
            return jsonify({
                'message': 'Venta no encontrada'
            }), 404

        return jsonify(venta.to_dict()), 200
    
    
    @staticmethod
    def show_detalles(id: int) -> tuple[Response, int]:

        venta = db.session.get(Venta, id)

        if venta is None:
            return jsonify({
                'message': 'Venta no encontrada'
            }), 404

        detalles_to_dict = [
            detalle.to_dict() for detalle in venta.detalles
        ]

        return jsonify(detalles_to_dict), 200

    
    
    @staticmethod
    def create(data: dict, user_id: int) -> tuple[Response, int]:

        detalles_data = data.get('detalles')

        if not isinstance(detalles_data, list) or not detalles_data:
            return jsonify({
                'message': 'La venta debe contener al menos un detalle'
            }), 400

        productos_venta = {}
        total = Decimal('0.00')

        for detalle in detalles_data:

            if not isinstance(detalle, dict):
                return jsonify({
                    'message': 'Formato de detalle inválido'
                }), 400

            producto_id = detalle.get('producto_id')
            cantidad = detalle.get('cantidad')

            if (
                not isinstance(producto_id, int)
                or isinstance(producto_id, bool)
                or producto_id <= 0
                or not isinstance(cantidad, int)
                or isinstance(cantidad, bool)
                or cantidad <= 0
            ):
                return jsonify({
                    'message': 'Producto y cantidad deben ser válidos'
                }), 400

            if producto_id in productos_venta:
                return jsonify({
                    'message': 'No se puede repetir un producto en la venta'
                }), 400

            producto = db.session.execute(
                db.select(Producto)
                .where(Producto.id == producto_id)
                .with_for_update()
            ).scalar_one_or_none()

            if producto is None:
                return jsonify({
                    'message': f'Producto {producto_id} no encontrado'
                }), 404

            if producto.activo != 'S':
                return jsonify({
                    'message': f'El producto {producto.nombre} está inactivo'
                }), 400

            if producto.stock_actual < cantidad:
                return jsonify({
                    'message': f'Stock insuficiente para {producto.nombre}'
                }), 400

            precio_unitario = Decimal(str(producto.precio_venta))
            subtotal = precio_unitario * cantidad

            productos_venta[producto_id] = {
                'producto': producto,
                'cantidad': cantidad,
                'precio_unitario': precio_unitario,
                'subtotal': subtotal
            }

            total += subtotal

        try:
            venta = Venta(
                total=total,
                user_id=int(user_id)
            )

            db.session.add(venta)
            db.session.flush()

            for item in productos_venta.values():

                producto = item['producto']
                cantidad = item['cantidad']

                detalle_venta = DetalleVenta(
                    venta_id=venta.id,
                    producto_id=producto.id,
                    cantidad=cantidad,
                    precio_unitario=item['precio_unitario'],
                    subtotal=item['subtotal']
                )

                movimiento = MovimientoStock(
                    tipo_movimiento='salida',
                    cantidad=cantidad,
                    motivo=f'Venta N.º {venta.id}',
                    producto_id=producto.id,
                    user_id=int(user_id)
                )

                producto.stock_actual -= cantidad

                db.session.add(detalle_venta)
                db.session.add(movimiento)

            db.session.flush()

            respuesta = {
                'venta': venta.to_dict(),
                'detalles': [
                    detalle.to_dict()
                    for detalle in venta.detalles
                ]
            }

            db.session.commit()

            return jsonify(respuesta), 201

        except SQLAlchemyError:
            db.session.rollback()

            return jsonify({
                'message': 'Error al registrar la venta'
            }), 500

