# Módulo 2: Manejo de strings

reporte = "ID_SENSOR:T-21,LOC:Planta_Norte,TEMP:45.8,STATUS:OK"

partes = reporte.split(",")

id_sensor = partes[0].split(":")[1]
ubicacion = partes[1].split(":")[1]
temperatura = float(partes[2].split(":")[1])
estado = partes[3].split(":")[1]

print("*** REPORTE DE SENSOR ***")
print("ID:", id_sensor)
print("Ubicación:", ubicacion)
print("Temperatura:", temperatura, "°C")
print("Estado:", estado)

# Validador de lote
codigo_lote = "LOT-45A-X-B-24"

valido = len(codigo_lote) == 12 and \
         codigo_lote.startswith("LOT-") and \
         codigo_lote.endswith("-24") and \
         codigo_lote[7] in ("X", "Y")

print("\nCódigo del lote:", "Válido" if valido else "Inválido")
