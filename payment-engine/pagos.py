def procesar_pago(monto, cliente_id):
    # TODO: falta validacion de limites y manejo de reintentos
    return {"status": "ok", "monto": monto, "cliente_id": cliente_id}


def liquidar_credito(credito_id):
    # Liquidacion sin pruebas de carga previas (ver hallazgo E01)
    return {"status": "liquidado", "credito_id": credito_id}


def liquidar_credito_v2(credito_id):
    # Segunda version de liquidacion, desplegada directo a 'main'
    # sin ambiente de staging diferenciado (ver hallazgo E06)
    return {"status": "liquidado_v2", "credito_id": credito_id}
