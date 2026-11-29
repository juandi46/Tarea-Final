mapa_bme680 = {
    "0x60": {"status": True,"calib_val": 12,"limit": 100},
    "0x61": {"status": True,"calib_val": 55,"limit": 200},
    "0x62": {"status": False,"calib_val": 88,"limit": 90}
}

# Control numerico de consultas
MAX_CONSULTAS = 10
contador = 0


print("Escriba una direccion o nombre.")
print("Ejemplo: 0x60 o REG_60")
print("Escriba 'SALIR' para terminar.")

while contador < MAX_CONSULTAS:

    entrada = input("\nIngrese direccion o registro: ").strip().upper()
    if entrada == "SALIR":
        print("Programa finalizado.")
        break
    if not entrada:
        print("Error: entrada vacia.")
        continue
    contador += 1

    # Buscar directamente por direccion
    direccion = entrada.lower()
    registro = mapa_bme680.get(direccion)

    # Si no existe, buscar por nombre
    if registro is None:
        for clave, datos in mapa_bme680.items():
            if datos.get("nombre", "").upper() == entrada:
                direccion = clave
                registro = datos
                break

    # Mostrar resultados
    if registro is not None:
        print(" REGISTRO ENCONTRADO")
        print(f"Direccion : {direccion}")
        print(f"Nombre    : {registro.get('nombre', 'N/D')}")
        print(f"Estado    : {registro.get('status', 'N/D')}")
        print(f"Calibracion: {registro.get('calib_val', 'N/D')}")
        print(f"Limite    : {registro.get('limit', 'N/D')}")
    else:
        print("Registro no encontrado.")
        print(f"Consultas realizadas: "f"{contador}/{MAX_CONSULTAS}")
else:
    print("\nLimite maximo de consultas alcanzado.")
print("Fin del sistema.")