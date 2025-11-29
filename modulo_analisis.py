from gestion_inventario import inventario

def analizar_componente(comp):
    lecturas = comp["lecturas"]
    return {
        "promedio": sum(lecturas) / len(lecturas),
        "max": max(lecturas),
        "min": min(lecturas)
    }

print("Análisis S-101:", analizar_componente(inventario[0]))

# Filtrar sensores críticos
sensores_criticos = list(filter(lambda c: c["tipo"] == "Sensor" and c["ubicacion"] == "Planta_Norte", inventario))

ids_sensores = list(map(lambda c: c["id"], sensores_criticos))

print("Sensores críticos:", ids_sensores)
