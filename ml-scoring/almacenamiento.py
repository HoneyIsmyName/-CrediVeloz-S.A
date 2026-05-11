def guardar_datos_cliente(datos_cliente):
    # Almacenamiento de datos personales SIN cifrado (ver hallazgo E02)
    with open("clientes.db", "a") as f:
        f.write(str(datos_cliente) + "\n")
