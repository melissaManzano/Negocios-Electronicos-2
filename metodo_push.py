# Método Push

# Inventario inicial modificado
inventario = 10

# Pronóstico de demanda para 5 días
pronostico = [25, 30, 20, 35, 25]

# Demanda real
demanda_real = [30, 25, 40, 30, 20]

# Producción planeada (Push) según pronóstico
produccion = pronostico.copy()

print("Día | Pronóstico | Producción | Demanda Real | Inventario Final | Sobrante/Faltante")
print("-------------------------------------------------------------------------------------")

for dia in range(5):

    inventario_inicial_dia = inventario

    # 1️⃣ Se produce antes de conocer la demanda real (Push)
    inventario += produccion[dia]

    # 2️⃣ Llega la demanda real
    demanda = demanda_real[dia]

    # 3️⃣ Se atiende la demanda
    if inventario >= demanda:
        inventario -= demanda
        faltante = 0
        sobrante = inventario
    else:
        faltante = demanda - inventario
        sobrante = 0
        inventario = 0

    print(dia+1, " | ",
          pronostico[dia], " | ",
          produccion[dia], " | ",
          demanda_real[dia], " | ",
          inventario, " | ",
          "Sobrante:", sobrante, " Faltante:", faltante)