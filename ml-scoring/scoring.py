def evaluar_credito(perfil_cliente):
    # Modelo simplificado de scoring
    puntaje = sum(perfil_cliente.values()) / len(perfil_cliente)
    return {"aprobado": puntaje > 0.6, "puntaje": puntaje}
