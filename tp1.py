# 2.1.	Crea un código que imprima en pantalla la expresión “Mi Primer Código En Python.” 

print("mi primer codigo en python")
print("----------------------------------------------------")

# 2.2.	Crea un código que imprima en pantalla la siguiente expresión. 

"""
A B C 
D E F
G H Y  """

letras = [["A", "B", "C"],
            ["D","E","F"],
            ["G", "H","I"]]

for fila in letras:
    print(" ".join(fila))


print("----------------------------------------------------")

""" 2.3.	Crea un código que le permita ingresar una respuesta al usuario, haciéndole la siguiente pregunta:

¿Qué estás estudiando?

El código debe poder imprimir en pantalla lo ingresado por el usuario (utilizando print).

 """

# respuesta = input("Que estas estudiando?\n")
# print("el usuario estudia", respuesta)
print("----------------------------------------------------")

""" 2.4.	Crea un código que le permita ingresar una respuesta al usuario, haciéndole la siguiente pregunta:

¿En qué país vives?

El código debe poder imprimir en pantalla lo ingresado por el usuario (utilizando print).
 """

# pais= input("en que pais vives? \n")
# print("el usuario vive en: ", pais)
# print("----------------------------------------------------")

""" 2.5.	Declara dos variables, llamadas nombre y edad.

Asigna a la variable nombre el valor "David Bowman", y a la edad, el valor 51.
 """

# nombre = "David Bowman"
# edad = 51 

""" 2.6.	Crea tres variables:

●	nombre
●	apellido
●	nombrecompleto

A nombre, asígnale el valor "Julia", y en apellido, asigna el valor "Roberts". Finalmente, construye la variable nombrecompleto concatenando las variables (recuerda sumar un espacio intermedio). """

nombre = "Julia"
apellido = "Roberts"
#fstring
nombreCompleto = f"{nombre} {apellido}"

print(nombreCompleto)
print("----------------------------------------------------")

""" 2.7.	Declara la variable materia, asígnale el valor "Ingeniería del conocimiento", y muestra en pantalla la frase:

Estás estudiando “materia”

Para ello deberás concatenar la primera parte de la frase con el valor que asumirá la variable. Recuerda agregar un espacio antes de concatenar la variable al resto del texto.

 """
materia = "Ingenieria del conocimiento"
frase = "Estas estudiando " + materia

print(frase)
print("----------------------------------------------------")

#2.8.	Convierte el valor de num1 (num1=35) en un int e imprime el tipo de dato que resulta

num1 = 35
int(num1)

print(type(num1))
print("----------------------------------------------------")
""" 2.9.	Necesitamos imprimir el nombre y número de asociado dentro de la siguiente frase:

“Estimado/a (nombre_asociado), su número de asociado es: (numero_asociado)”
 """

nombreAsociado = "Nicolas Cuadrado"
numeroAsociado = "456544"

print("Estimado/a "+ nombreAsociado +", su numero de asociado es: "+ numeroAsociado)
print("----------------------------------------------------")

# 2.10.	Muestra en pantalla el cociente (división al piso) de los siguientes dos números: 874 dividido entre 27.

print(874/27)
print("----------------------------------------------------")

# 2.11.	Redondea el número 10.676767 al entero más próximo, y muestra en pantalla el resultado.

num = 10.676767
print(round(num))
print("----------------------------------------------------")

# 2.12.	Gestión de inventario con tuplas:

# Consigna: Una tienda tiene un inventario de productos, cada producto tiene un nombre, precio y cantidad disponible.
#  Representa cada producto como una tupla (nombre, precio, cantidad).
#  Escribe una función que reciba una lista de productos (tuplas) y devuelva el producto más caro.

def producto_mas_caro(lista_productos):
    mas_caro = lista_productos[0]

    for producto in lista_productos:
        if productos[1] > mas_caro:
            mas_caro = producto

    return mas_caro


productos = [ ("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30) ]

print("El prducto mas caro es ", producto_mas_caro(productos))

print("----------------------------------------------------")

# 2.13.	Registro de estudiantes con diccionarios:

# Consigna: Una escuela lleva un registro de estudiantes donde la clave es el número de matrícula y 
# el valor es un diccionario con nombre, edad y calificaciones en distintas materias. 
# Escribe una función que reciba el registro de estudiantes y devuelva el promedio de calificaciones de un estudiante
# dado su número de matrícula.

""" estudiantes = {
    101: {"nombre": "Ana", "edad": 16, "calificaciones": {"matemáticas": 85, "ciencias": 90}},
    102: {"nombre": "Luis", "edad": 17, "calificaciones": {"matemáticas": 78, "ciencias": 88}}
}

def promedio_estudiante(lista_estudiantes, matricula):
    
    if matricula in lista_estudiantes:
    
        calificaciones = lista_estudiantes[matricula]["calificaciones"].values()
        promedio = sum(calificaciones) / len(calificaciones)
        nombre = lista_estudiantes[matricula]["nombre"]
        return nombre, promedio
    
    else:
        return None, None

matricula_ingresada = int(input("Ingrese el número de matrícula: "))

nombre, promedio = promedio_estudiante(estudiantes, matricula_ingresada)

if nombre:
    print(f"El estudiante {nombre} tiene un promedio de {promedio}")
else:
    print("Matrícula no encontrada") """

print("----------------------------------------------------")

# 2.14.	Análisis de datos meteorológicos con arrays:

# Consigna: Un meteorólogo registra las temperaturas diarias durante un mes y las almacena en un array. 
# Escribe una función que reciba este array y devuelva la temperatura media del mes, la máxima y la mínima.

temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]

def temp_media(temperaturas):

    media = sum(temperaturas)/len(temperaturas)
    return media

print("la temperatura media es:", temp_media(temperaturas))
print("la temperatura minima es: ", min(temperaturas))
print("la temperatura maxima es: ", max(temperaturas))


print("----------------------------------------------------")

# 2.16.	Creación de un perfil de usuario con **kwargs:

# Consigna: Escribe una función que reciba datos de un usuario como nombre, edad, correo electrónico, y cualquier otro dato adicional usando **kwargs. La función debe devolver un diccionario con toda la información del usuario.

# crear_perfil(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")

def calcular_promedio(*args):
    if args == 0:
        return "no se encontraron notas"
    else:
        promedio = sum(args)/len(args)
        return promedio
    

print("el promedio es: ", calcular_promedio(85, 90, 78, 92))
print("----------------------------------------------------")

# 2.16.	Creación de un perfil de usuario con **kwargs:

# Consigna: Escribe una función que reciba datos de un usuario como nombre, edad, correo electrónico, y cualquier otro dato adicional usando **kwargs. La función debe devolver un diccionario con toda la información del usuario.

def crear_perfil(**kwargs):
    return kwargs

perfil = crear_perfil(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")
print(perfil)

print("----------------------------------------------------")


# 2.17.	Administración de empleados con tuplas y diccionarios:

# Consigna: Una empresa quiere administrar la información de sus empleados, donde cada empleado se representa como una tupla (nombre, edad, salario). Escribe una función que reciba un diccionario donde la clave es el ID del empleado y el valor es la tupla con su información. La función debe devolver un diccionario con los empleados que ganan más de un salario dado.

empleados = {
    1: ("Ana", 30, 3000),
    2: ("Luis", 25, 2500),
    3: ("María", 35, 4000)
}

def mayor_salario(empleados, salario_dado):

    resultado = {}

    for id_empleados, datos in empleados.items:

        nombre, edad, salario = datos

        if salario > salario_dado:
            resultado[id_empleados] = datos
    return resultado

print("empleados con salario mayor a 2500")
print(mayor_salario(empleados, 2500))
print("----------------------------------------------------")


# 2.18.	Procesamiento de ventas con arrays:

# Consigna: Una tienda quiere procesar sus ventas diarias almacenadas en un array. Escribe una función que reciba el array de ventas diarias y devuelva el total de ventas y el promedio de ventas por día.

ventas_diarias = [200, 450, 300, 400, 350, 500, 600]

def procesar_ventas(ventas):
    total = sum(ventas)
    promedio = total / len(ventas)
    return total, promedio


total, promedio = procesar_ventas(ventas_diarias)
print("Total de ventas:", total)
print("Promedio de ventas por día:", round(promedio, 1))

print("----------------------------------------------------")

# 2.19.	Análisis de resultados deportivos con diccionarios:

# Consigna: Un club deportivo registra los resultados de sus partidos en un diccionario donde la clave es el nombre del equipo rival y el valor es una tupla con los goles anotados y recibidos. Escribe una función que calcule el total de goles anotados y recibidos en la temporada.

resultados = {
    "Equipo A": (3, 2),
    "Equipo B": (1, 1),
    "Equipo C": (4, 0)
}

def calcular_goles(resultados):

    goles_recibidos = 0
    goles_anotados = 0

    for rival, (anotados,recibidos) in resultados.items():
        goles_anotados += anotados
        goles_recibidos += recibidos

    return goles_anotados, goles_recibidos

total_anotados, total_recibidos = calcular_goles(resultados)
print("el total de goles anotados es: {total_anotados}")
print("el total de goles recibidos es: {total_recibidos}")

print("----------------------------------------------------")

# 2.20.	Configuración de una aplicación con **kwargs:

# Consigna: Escribe una función que reciba configuraciones opcionales para una aplicación como modo oscuro, idioma, notificaciones, etc., usando **kwargs. La función debe devolver un diccionario con las configuraciones aplicadas.

def configurar_app(**kwargs):
    
    configurar={}

    for clave, valor in kwargs.items():

        configurar[clave] = valor

config = configurar_app(modo_oscuro=True, idioma="es", notificaciones=False)

print(config)

print("----------------------------------------------------")

# 2.21.	Ordenamiento de datos con tuplas:

# Consigna: Escribe una función que reciba una lista de tuplas donde cada tupla contiene un nombre y una puntuación. La función debe devolver la lista ordenada por puntuación de mayor a menor.


def ordenar(puntuaciones):

    # Ordenamos por el segundo valor de la tupla (la puntuación), de mayor a menor
    return sorted(puntuaciones, key=lambda x: x[1], reverse=True)
    #reverse= true nos dice que lo ordene de mayor a menor, por defecto sorted lo hace de menor a mayor 
    
puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]
ordenadas = ordenar(puntuaciones)
print(ordenadas)
print("----------------------------------------------------")
# 2.22.	Planificación de viajes con tuplas y diccionarios:

# Consigna: Una agencia de viajes tiene diferentes paquetes turísticos, cada uno representado como una tupla (destino, precio, duración en días). Escribe una función que reciba una lista de estos paquetes y devuelva un diccionario con los destinos como claves y el precio total (precio por día * duración) como valor.


def calcular_precio_viaje(paquetes):

    precios = {}

    for destino, precio_dia,dias in paquetes:
        
        total = precio_dia*dias
        precios[destino] = total

    return precios

paquetes = [
    ("Paris", 200, 5),
    ("Roma", 150, 4),
    ("Londres", 180, 3)
]

resultados_viajes = calcular_precio_viaje(paquetes)
print(resultados_viajes)

print("----------------------------------------------------")

# 2.23.	Gestión de inventario con arrays:

# Consigna: Una tienda maneja su inventario de productos en un array donde cada índice representa un producto específico y su valor es la cantidad disponible. Escribe una función que reciba el array de inventario y un número de productos vendidos (otro array) y devuelva el inventario actualizado.

def inventario_actualizado(inventario, ventas):

    actualizado = []

    for i in range(len(inventario)):
        actualizado.append(inventario[i] - ventas[i])
    return actualizado

inventario = [50, 30, 20, 10]
ventas = [5, 10, 5, 2]
print("el inventario actualizado es:", inventario_actualizado(inventario,ventas))

print("----------------------------------------------------")


# Consigna: Escribe una función que reciba un número variable de nombres de eventos y los imprima en un formato de lista numerada. Utiliza *args para recibir los nombres de los eventos.

def organizar_eventos(*args):
    for i, evento in enumerate(args, start=1):
        print(f"{i}. {evento}")

organizar_eventos("Concierto", "Exposición de arte", "Conferencia")

print("----------------------------------------------------")
# 2.25.	Análisis financiero con **kwargs:

# Consigna: Escribe una función que reciba diferentes tipos de ingresos y gastos como **kwargs y calcule el balance final. La función debe manejar ingresos como positivos y gastos como negativos.

def analizar_finanzas(**kwargs):
    balance = 0
    for concepto, monto in kwargs.items():
        balance += monto
    return balance

resultado = analizar_finanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300, freelance=500)
print(f"Balance final: {resultado}")

# 2.26.	Registro de empleados con tuplas y **kwargs:

# Consigna: Escribe una función que reciba el nombre, edad, y salario de un empleado como parámetros obligatorios, y otros datos como dirección, número de teléfono, etc., como **kwargs. La función debe devolver un diccionario con toda la información del empleado.

def registro_empleado(nombre, edad, salario, **kwargs):
    empleado = {
        "nombre": nombre,
        "edad": edad,
        "salario": salario
    }
    
    # Agregar los datos opcionales que vengan en kwargs
    for clave, valor in kwargs.items():
        empleado[clave] = valor
    
    return empleado

empleado = registro_empleado("Ana", 30, 3000, direccion="Calle Falsa 123", telefono="123456789")
print(empleado)

# 2.27.	Estadísticas de ventas con arrays:

# Consigna: Escribe una función que reciba un array con las ventas de cada mes y devuelva un diccionario con el total de ventas, el promedio mensual, y el mes con mayores ventas.

def estadisticas_ventas(ventas):
    total = sum(ventas)                          
    promedio = total / len(ventas)               
    mayor_venta = max(ventas)                    
    mes_mayor = ventas.index(mayor_venta) + 1    
    
    return {
        "total_ventas": total,
        "promedio_mensual": promedio,
        "mes_mayores_ventas": mes_mayor,
        "valor_mayores_ventas": mayor_venta
    }


ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]
resultado = estadisticas_ventas(ventas_mensuales)
print(resultado)

# 2.28.	Organización de una biblioteca con diccionarios:

# Consigna: Una biblioteca registra sus libros en un diccionario donde la clave es el título del libro y el valor es otro diccionario con la información del autor, año de publicación, y género. Escribe una función que reciba este diccionario y devuelva una lista de todos los libros publicados después del año 2000.

def libros_post_2000(biblioteca):
    libros = []
    
    for titulo, info in biblioteca.items():
        if info["año"] > 2000:
            libros.append(titulo)
    
    return libros


biblioteca = {
    "El señor de los anillos": {"autor": "J.R.R. Tolkien", "año": 1954, "género": "Fantasía"},
    "Cien años de soledad": {"autor": "Gabriel García Márquez", "año": 1967, "género": "Realismo mágico"},
    "El código Da Vinci": {"autor": "Dan Brown", "año": 2003, "género": "Suspenso"}
}

resultado = libros_post_2000(biblioteca)
print(resultado)

# 2.29.	Registro de notas con tuplas y arrays:

# Consigna: Escribe una función que reciba una lista de tuplas donde cada tupla contiene el nombre de un estudiante y sus calificaciones en un array. La función debe devolver un diccionario con el nombre del estudiante como clave y su promedio de calificaciones como valor.

def calcular_promedios(notas_estudiantes):
    promedios = {}
    
    for nombre, calificaciones in notas_estudiantes:
        promedio = sum(calificaciones) / len(calificaciones)
        promedios[nombre] = promedio
    
    return promedios

notas_estudiantes = [
    ("Ana", [85, 90, 78]),
    ("Luis", [88, 92, 80]),
    ("María", [75, 85, 70])
]

resultado = calcular_promedios(notas_estudiantes)
print(resultado)

# 2.30.	Configuración de perfiles de usuario con **kwargs y arrays:

# Consigna: Escribe una función que reciba una lista de usuarios y sus preferencias de configuración como **kwargs. La función debe devolver un diccionario donde la clave es el nombre del usuario y el valor es un array con las configuraciones aplicadas.

def configurar_perfiles(usuarios, **kwargs):
    perfiles = {}

    for usuario in usuarios:
        #configuraciones como una lista de valores
        perfiles[usuario] = list(kwargs.values())

    return perfiles

usuarios = ["Ana", "Luis", "María"]
resultado = configurar_perfiles(usuarios, idioma="es", modo_oscuro=True, notificaciones=False)
print(resultado)

# 2.31.	Gestión de una red social con **kwargs y arrays:

# Consigna: Escribe una función que administre publicaciones de una red social. La función debe recibir el nombre del usuario, el texto de la publicación y un número variable de etiquetas usando **kwargs y arrays. Además, debe manejar opciones adicionales como visibilidad pública o privada. La función debe devolver un diccionario con todos los detalles de la publicación.

def publicar(usuario, texto, **kwargs):
    
    publicacion = {
        "usuario": usuario,
        "texto": texto,
        "etiquetas": kwargs.get("etiquetas", []),  # lista de etiquetas si existen
        "opciones": {}
    }
    
    for clave, valor in kwargs.items():
        if clave != "etiquetas":
            publicacion["opciones"][clave] = valor
    
    return publicacion

resultado = publicar(
    "Juan",
    "Mi primer post!",
    etiquetas=["#hola", "#primerPost"],
    visibilidad="publica",
    likes=100
)

print(resultado)

# 2.32.	Simulación de ventas con tuplas, arrays, y *args:

# Consigna: Una empresa quiere simular las ventas de diferentes productos. Escribe una función que reciba un número variable de ventas (tuplas) donde cada tupla contiene el producto, la cantidad vendida, y el precio por unidad. La función debe devolver el total de ingresos generados por las ventas.

def simular_ventas(*args):
    total_ingresos = 0
    
    for venta in args:
        producto, cantidad, precio_unitario = venta
        total_ingresos += cantidad * precio_unitario
    
    return total_ingresos

resultado = simular_ventas(
    ("Producto A", 10, 15.0),
    ("Producto B", 5, 25.0),
    ("Producto C", 3, 50.0)
)

print("Total de ingresos:", resultado)

# 2.33.	Sistema de reservas con tuplas y diccionarios:

# Consigna: Un hotel maneja sus reservas utilizando un diccionario donde la clave es la fecha y el valor es una lista de tuplas, cada tupla contiene el nombre del huésped, la habitación asignada y el precio. Escribe una función que permita hacer una nueva reserva verificando primero si la habitación está disponible en la fecha seleccionada.

def hacer_reserva(reservas, fecha, nombre, habitacion, precio):
    if fecha not in reservas:
        reservas[fecha] = []
    
    for reserva in reservas[fecha]:
        if reserva[1] == habitacion:
            return f"La habitación {habitacion} ya está ocupada en {fecha}."
    
    reservas[fecha].append((nombre, habitacion, precio))
    return f"✅ Reserva confirmada para {nombre} en la habitación {habitacion} el {fecha}."


reservas = {
    "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
    "2024-08-16": [("Luis", 101, 150)]
}

print(hacer_reserva(reservas, "2024-08-15", "María", 101, 160))  # Ocupada
print(hacer_reserva(reservas, "2024-08-15", "Pedro", 103, 200))  # Disponible
print(hacer_reserva(reservas, "2024-08-17", "Sofía", 101, 170))  # Nueva fecha

print(reservas)

# 2.34.	Análisis de resultados de encuestas con diccionarios y arrays:

# Consigna: Una empresa realiza encuestas de satisfacción y registra las respuestas en un diccionario donde la clave es la pregunta y el valor es un array con las respuestas recibidas. Escribe una función que calcule la frecuencia de cada respuesta para cada pregunta y devuelva un diccionario con estos resultados.

def analizar_encuestas(encuestas):
    resultados = {}
    
    for pregunta, respuestas in encuestas.items():
        #frecuencia de cada respuesta
        frecuencia = {}
        for r in respuestas:
            frecuencia[r] = frecuencia.get(r, 0) + 1
        # Guarda los resultados en el diccionario
        resultados[pregunta] = frecuencia
    
    return resultados

encuestas = {
    "¿Cómo califica el servicio?": [5, 4, 5, 3, 5, 4],
    "¿Recomendaría nuestro producto?": [1, 1, 0, 1, 1, 0]
}

print(analizar_encuestas(encuestas))

# 2.35.	Optimización de rutas con arrays y tuplas:

# Consigna: Una empresa de logística necesita optimizar sus rutas de entrega. Cada ruta se representa como una tupla (origen, destino, distancia). Escribe una función que reciba una lista de rutas y un array con las distancias máximas permitidas para cada ruta. La función debe devolver las rutas que cumplen con las restricciones.

def optimizar_rutas(rutas, distancias_max):
    rutas_validas = []
    
    for i, ruta in enumerate(rutas):
        origen, destino, distancia = ruta
        if distancia <= distancias_max[i]:
            rutas_validas.append(ruta)
    
    return rutas_validas

rutas = [
    ("Madrid", "Barcelona", 620),
    ("Madrid", "Valencia", 350),
    ("Barcelona", "Valencia", 350)
]

distancias_max = [600, 400, 500]

print(optimizar_rutas(rutas, distancias_max))

# 2.36.	Gestión de inventarios en múltiples tiendas con diccionarios y **kwargs:

# Consigna: Escribe una función que gestione el inventario de una cadena de tiendas. La función debe recibir el nombre de la tienda, el producto y la cantidad a actualizar usando **kwargs. Debe manejar un diccionario donde la clave es el nombre de la tienda y el valor es otro diccionario con los productos y sus cantidades. La función debe actualizar el inventario y devolver el estado actual.

def actualizar_inventario(inventario, tienda, **kwargs):
    
    if tienda not in inventario:
        inventario[tienda] = {}  # Si no existe, la creamos
    
    for producto, cambio in kwargs.items():
        # Si el producto no está en la tienda, lo inicializa en 0
        if producto not in inventario[tienda]:
            inventario[tienda][producto] = 0
        
        # Actualizamos la cantidad
        inventario[tienda][producto] += cambio

    return inventario

inventario = {
    "Tienda A": {"producto_1": 50, "producto_2": 30},
    "Tienda B": {"producto_1": 20, "producto_2": 40}
}

print(actualizar_inventario(inventario, tienda="Tienda A", producto_1=10, producto_2=-5))

# 2.37.	Análisis de tendencias en redes sociales con arrays y tuplas:

# Consigna: Una empresa de marketing digital desea analizar las tendencias de hashtags en las redes sociales. Escribe una función que reciba un array de hashtags y una lista de tuplas donde cada tupla contiene un hashtag y su frecuencia de uso. La función debe devolver los hashtags que han sido mencionados más de una cierta cantidad de veces.

def analizar_tendencias(hashtags, tendencias, minimo):
    # Convertimos la lista de hashtags en un set para buscar más rápido
    hashtags_unicos = set(hashtags)
    
    # Filtramos las tendencias que estén en el array y superen el mínimo
    resultado = [hashtag for hashtag, frecuencia in tendencias 
                if hashtag in hashtags_unicos and frecuencia > minimo]
    
    return resultado

hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]

print(analizar_tendencias(hashtags, tendencias, minimo=100))

# 2.38.	Administración de suscripciones con diccionarios, arrays, y **kwargs:

# Consigna: Escribe una función que gestione las suscripciones a un servicio en línea. La función debe recibir el nombre del usuario, el tipo de suscripción (mensual, anual), y cualquier o	tra opción adicional usando **kwargs. La función debe actualizar un diccionario que almacene el historial de suscripciones de los usuarios y devolver el estado actualizado.

suscripciones = {
    "Jose": ["mensual", "anual"],
    "Ana": ["mensual"]
}

suscripciones = {
    "Jose": ["mensual", "anual"],
    "Ana": ["mensual"]
}

def actualizar_suscripcion(usuario, suscripcion, **kwargs):
    # Si el usuario no está, lo agrega
    if usuario not in suscripciones:
        suscripciones[usuario] = []
    
    # Agregamos la nueva suscripción al historial
    suscripciones[usuario].append(suscripcion)
    
    if kwargs:
        
        if "_opciones" not in suscripciones:
            suscripciones["_opciones"] = {}
        suscripciones["_opciones"][usuario] = kwargs
    
    return suscripciones

estado = actualizar_suscripcion(usuario="Luis", suscripcion="mensual", auto_renovacion=True)

print(estado)

# 2.39.	Simulación de mercado bursátil con arrays y tuplas:

# Consigna: Escribe una función que simule el comportamiento de acciones en un mercado bursátil. La función debe recibir un array con los precios diarios de una acción y una lista de tuplas donde cada tupla contiene un día y un precio de compra o venta. La función debe devolver el beneficio o pérdida total si las acciones se hubieran comprado y vendido en los días especificados.

precios_diarios = [100, 105, 102, 110, 108]
operaciones = [("compra", 0), ("venta", 3), ("compra", 2), ("venta", 4)]

def simulacion_bursatil(precios, operaciones):
    beneficio = 0
    acciones = 0  # cantidad de acciones en mano
    
    for operacion, dia in operaciones:
        precio = precios[dia]
        
        if operacion == "compra" and acciones == 0:
            acciones = 1
            beneficio -= precio  # gastamos dinero
        elif operacion == "venta" and acciones == 1:
            acciones = 0
            beneficio += precio  # ganamos dinero
    
    return beneficio

resultado = simulacion_bursatil(precios_diarios, operaciones)
print("Beneficio total:", resultado)

# 2.40.	Análisis de rendimiento académico con diccionarios y arrays:

# Consigna: Una universidad lleva un registro de las calificaciones de los estudiantes en diferentes materias. Cada estudiante tiene un ID único y su información se almacena en un diccionario donde la clave es el ID y el valor es otro diccionario con las materias y sus respectivas calificaciones (arrays). Escribe una función que reciba este diccionario y devuelva un ranking de estudiantes basado en su promedio general.

def ranking_estudiantes(estudiantes):
    promedios = {}
    
    for id_estudiante, materias in estudiantes.items():
        total = 0
        cantidad = 0
        for notas in materias.values():
            total += sum(notas)
            cantidad += len(notas)
        promedio_general = total / cantidad
        promedios[id_estudiante] = promedio_general
    
    # Ordenamos los estudiantes por promedio de mayor a menor
    ranking = sorted(promedios.items(), key=lambda x: x[1], reverse=True)
    
    return ranking

estudiantes = {
    101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]},
    102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]},
    103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}
}

resultado = ranking_estudiantes(estudiantes)
print(resultado)


