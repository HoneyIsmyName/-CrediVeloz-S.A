def procesar_pago(monto, cliente_id):
    # TODO: falta validacion de limites y manejo de reintentos
    return {"status": "ok", "monto": monto, "cliente_id": cliente_id}
