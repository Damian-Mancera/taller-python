# Inventario (listas y diccionarios)
inventario = [
    {"id": "S-101", "tipo": "Sensor", "ubicacion": "Planta_Norte", "lecturas": [45.5, 46.0, 44.8]},
    {"id": "M-202", "tipo": "Motor", "ubicacion": "Planta_Sur", "lecturas": [120, 122, 121]},
    {"id": "V-303", "tipo": "Válvula", "ubicacion": "Planta_Norte", "lecturas": [30, 29.8, 31]}
]

# Promedio del Sensor S-101
for comp in inventario:
    if comp["id"] == "S-101":
        print("Promedio lecturas S-101:", sum(comp["lecturas"]) / 3)

# Sets de experimentos
equipo_A = {("EXP-001", "2023-10-01"), ("EXP-002", "2023-10-02"), ("EXP-003", "2023-10-03")}
equipo_B = {("EXP-002", "2023-10-02"), ("EXP-004", "2023-10-04"), ("EXP-001", "2023-10-01")}

print("\nIntersección:", equipo_A & equipo_B)
print("Unión:", equipo_A | equipo_B)
print("Solo A:", equipo_A - equipo_B)

# Clasificador de inventario (bucles y condicionales)
sensores = []
motores = []
valvulas = []

for comp in inventario:
    if comp["tipo"] == "Sensor":
        sensores.append(comp["id"])
    elif comp["tipo"] == "Motor":
        motores.append(comp["id"])
    else:
        valvulas.append(comp["id"])

print("\nSensores:", sensores)
print("Motores:", motores)
print("Válvulas:", valvulas)

# Simulador de llenado
volumen_actual = 0
tasa_flujo = 50.5

while volumen_actual < 1000:
    volumen_actual += tasa_flujo
    print("Volumen:", volumen_actual)
    if volumen_actual > 950:
        print("ALERTA: Tanque casi lleno")
        break

print("Simulación de llenado detenida")
