# Andres Felipe Agudelo Pabon
# 213022_1176
# Ingeniería de Sistemas
# Código Fuente: autoría propia


sesiones = [
    [101, 240, 12],
    [102, 45, 5],
    [103, 120, 2],
    [104, 90, 6],
    [105, 200, 8],
    [106, 181, 9],
    [107, 59, 2],
    [108, 60, 3],
    [109, 180, 9],
    [110, 181, 8],
    [111, 240, 3],
    [112, 30, 10],
    [113, 150, 7],
    [114, 75, 2],
    [115, 300, 15],
    [116, 59, 2],
    [117, 60, 2],
    [118, 180, 8],
    [119, 181, 10],
    [120, 90, 3],
]


def clasificacion_a(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    if duracion < 60 or clics < 3:
        return "Bajo"
    return "Medio"


print("Informe de compromiso por sesión")
print("---------------------------------")
for sesion in sesiones:
    id_cliente, duracion, clics = sesion
    clasificacion = clasificacion_a(duracion, clics)
    print(f"Cliente {id_cliente}: {clasificacion}")