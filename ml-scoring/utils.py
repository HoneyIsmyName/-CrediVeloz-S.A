def normalizar_perfil(perfil_cliente):
    # Funcion nueva sin pruebas unitarias asociadas (ver hallazgo E04)
    return {k: float(v) for k, v in perfil_cliente.items()}
