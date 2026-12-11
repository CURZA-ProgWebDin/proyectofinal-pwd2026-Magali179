
from flask import Response, jsonify
from sqlalchemy import func
from sqlalchemy.exc import SQLAlchemyError

from app.models import db
from app.models.venta import Venta
from app.models.detalle_venta import DetalleVenta
from app.models.devolucion import Devolucion
from app.models.producto import Producto
from app.models.movimientos_stock import MovimientoStock


class DevolucionesController:

    @staticmethod
    def get_all() -> tuple[Response, int]:
        devoluciones_list = db.session.execute(
        db.select(Devolucion).order_by(db.desc(Devolucion.id))
    ).scalars().all()

        devoluciones_to_dict = [
        devolucion.to_dict() for devolucion in devoluciones_list
    ]

        return jsonify(devoluciones_to_dict), 200
    
    @staticmethod
    def show(id: int) -> tuple[Response, int]:
        devolucion = db.session.get(Devolucion, id)

        if devolucion is None:
            return jsonify({
            'message': 'Devolución no encontrada'
        }), 404

        return jsonify(devolucion.to_dict()), 200
    
    @staticmethod
    def create(data, user_id):

        try:
            venta_id = data.get('venta_id')
            detalle_venta_id = data.get('detalle_venta_id')
            cantidad = data.get('cantidad')
            motivo = data.get('motivo')

            if not all([venta_id, detalle_venta_id, cantidad, motivo]):
                return jsonify({
                    'message': 'Todos los campos son requeridos'
                }), 400

            if (
                isinstance(cantidad, bool)
                or not isinstance(cantidad, int)
                or cantidad <= 0
            ):
                return jsonify({
                    'message': 'La cantidad debe ser un entero positivo'
                }), 400

            venta = db.session.execute(
                db.select(Venta).where(
                    Venta.id == venta_id
                )
            ).scalar_one_or_none()

            if not venta:
                return jsonify({
                    'message': 'La venta no existe'
                }), 404

            detalle = db.session.execute(
                db.select(DetalleVenta)
                .where(
                    DetalleVenta.id == detalle_venta_id,
                    DetalleVenta.venta_id == venta_id
                )
                .with_for_update()
            ).scalar_one_or_none()

            if not detalle:
                return jsonify({
                    'message': 'El detalle no pertenece a la venta'
                }), 404

            devuelto = db.session.execute(
                db.select(
                    func.coalesce(func.sum(Devolucion.cantidad), 0)
                ).where(
                    Devolucion.detalle_venta_id == detalle.id
                )
            ).scalar_one()

            disponible_devolver = detalle.cantidad - devuelto

            if cantidad > disponible_devolver:
                return jsonify({
                    'message': 'La cantidad supera lo pendiente de devolución',
                    'cantidad_comprada': detalle.cantidad,
                    'cantidad_devuelta': devuelto,
                    'cantidad_disponible_devolver': disponible_devolver
                }), 400

            producto = db.session.execute(
                db.select(Producto)
                .where(Producto.id == detalle.producto_id)
                .with_for_update()
            ).scalar_one_or_none()

            if not producto:
                return jsonify({
                    'message': 'No se encontró el producto'
                }), 404

            devolucion = Devolucion(
                venta_id=venta.id,
                user_id=int(user_id),
                detalle_venta_id=detalle.id,
                cantidad=cantidad,
                motivo=motivo
            )

            producto.stock_actual += cantidad

            movimiento = MovimientoStock(
                tipo_movimiento='entrada',
                cantidad=cantidad,
                motivo=f'Devolución de venta #{venta.id}: {motivo}',
                producto_id=producto.id,
                user_id=int(user_id)
            )

            db.session.add(devolucion)
            db.session.add(movimiento)

            db.session.flush()

            respuesta = devolucion.to_dict()

            db.session.commit()

            return jsonify({
                'message': 'Devolución registrada correctamente',
                'devolucion': respuesta,
                'stock_actual': producto.stock_actual
            }), 201

        except SQLAlchemyError:
            db.session.rollback()

            return jsonify({
                'message': 'Error en la base de datos al registrar la devolución'
            }), 500
