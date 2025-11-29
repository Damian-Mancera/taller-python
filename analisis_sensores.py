# Módulo 1: Variables y operadores

# Conversor de unidades
temperatura_celsius = 35.5
fahrenheit = temperatura_celsius * 9/5 + 32
kelvin = temperatura_celsius + 273.15

print("=== Conversor de Temperatura ===")
print("Celsius:", temperatura_celsius)
print("Fahrenheit:", fahrenheit)
print("Kelvin:", kelvin)

# Monitor de caldera
temp_caldera = 95.2
presion_caldera = 101.5
operador_presente = True

alarma_critica = (temp_caldera > 100.0 and presion_caldera > 103.0) or \
                 (temp_caldera > 105.0 and not operador_presente)

print("\n=== Monitor de Seguridad ===")
print("Alarma crítica:", alarma_critica)
