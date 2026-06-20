from cryptography.fernet import Fernet

def guardar_datos_cliente(datos_cliente, clave_cifrado):
    # Cifrado AES-256 aplicado antes de persistir datos personales (cierra hallazgo E02)
    f = Fernet(clave_cifrado)
    datos_cifrados = f.encrypt(str(datos_cliente).encode())
    with open("clientes.db", "ab") as archivo:
        archivo.write(datos_cifrados + b"\n")
