# ==========================================
# BLOQUE 1: CLASE LIBRO (Ejercicios 1 al 12)
# ==========================================

# Ejercicio 1: Clase vacía y el concepto de plantilla
class Libro:
    pass

mi_libro = Libro()


# Ejercicio 2: El constructor __init__ y el título
class Libro:
    def __init__(self, titulo):
        self.titulo = titulo

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus")


# Ejercicio 3: Agregar autor y año (Tipos de datos)
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992)


# Ejercicio 4: Método para obtener información (return)
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def obtener_titulo(self):
        return self.titulo

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992)
print(mi_libro.obtener_titulo())


# Ejercicio 5: El método obtener_descripcion
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def obtener_titulo(self):
        return self.titulo

    def obtener_descripcion(self):
        return f"{self.titulo} ({self.anio}) por {self.autor}"

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992)
print(mi_libro.obtener_descripcion())


# Ejercicio 6: Acción para modificar atributos
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def obtener_titulo(self):
        return self.titulo

    def obtener_descripcion(self):
        return f"{self.titulo} ({self.anio}) por {self.autor}"

    def cambiar_anio(self, nuevo_anio):
        self.anio = nuevo_anio

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992)
mi_libro.cambiar_anio(1993)


# Ejercicio 7: Reutilización de código (self interno)
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def obtener_titulo(self):
        return self.titulo

    def obtener_descripcion(self):
        return f"{self.titulo} ({self.anio}) por {self.autor}"

    def cambiar_anio(self, nuevo_anio):
        self.anio = nuevo_anio

    def reimprimir(self, nuevo_anio):
        self.cambiar_anio(nuevo_anio)
        return f"El libro fue reimpreso en {nuevo_anio}"

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992)
print(mi_libro.reimprimir(2020))


# Ejercicio 8: Inicializar listas vacías y .append()
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.generos = []

    def agregar_genero(self, nuevo_genero):
        self.generos.append(nuevo_genero)

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992)
mi_libro.agregar_genero("Autoayuda")
mi_libro.agregar_genero("Psicología")


# Ejercicio 9: El método .join() para textos
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.generos = []

    def agregar_genero(self, nuevo_genero):
        self.generos.append(nuevo_genero)

    def listar_generos(self):
        return ", ".join(self.generos)

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992)
mi_libro.agregar_genero("Autoayuda")
mi_libro.agregar_genero("Psicología")
print(mi_libro.listar_generos())


# Ejercicio 10: Validación de duplicados con not in
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.generos = []

    def agregar_genero(self, nuevo_genero):
        if nuevo_genero not in self.generos:
            self.generos.append(nuevo_genero)

    def listar_generos(self):
        return ", ".join(self.generos)

mi_libro = Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992)
mi_libro.agregar_genero("Autoayuda")
mi_libro.agregar_genero("Autoayuda")  # No se duplica
print(mi_libro.listar_generos())


# Ejercicio 11: Filtrado de objetos con bucle for
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def obtener_descripcion(self):
        return f"{self.titulo} ({self.anio}) por {self.autor}"

    def es_clasico(self):
        if self.anio < 2000:
            return True
        else:
            return False

libros = [
    Libro("Los hombres son de Marte, las mujeres son de Venus", "John Gray", 1992),
    Libro("Padre Rico, Padre Pobre", "Robert Kiyosaki", 1997),
    Libro("Hábitos Atómicos", "James Clear", 2018),
    Libro("El poder del ahora", "Eckhart Tolle", 1997)
]

for libro in libros:
    if libro.es_clasico():
        print("Clásico:", libro.obtener_descripcion())


# Ejercicio 12: Comparar dos objetos entre sí
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def es_mas_antiguo_que(self, otro_libro):
        if self.anio < otro_libro.anio:
            return True
        else:
            return False

libro_1 = Libro("Padre Rico, Padre Pobre", "Robert Kiyosaki", 1997)
libro_2 = Libro("Hábitos Atómicos", "James Clear", 2018)

if libro_1.es_mas_antiguo_que(libro_2):
    print(f"{libro_1.titulo} es más antiguo que {libro_2.titulo}")
else:
    print(f"{libro_1.titulo} no es más antiguo que {libro_2.titulo}")


# =========================================================
# BLOQUE 2: CLASES PERSONA Y PRODUCTO (Ejercicios 13 al 16)
# =========================================================

# Ejercicio 13: Clase Persona y ciclo while
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

personas = []
while True:
    nombre = input("Ingrese el nombre de la persona (o 'fin' para terminar): ")
    if nombre.lower() == "fin":
        break
    edad = int(input("Ingrese la edad: "))
    personas.append(Persona(nombre, edad))


# Ejercicio 14: Mayoría de edad con if/else y for
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def es_mayor_de_edad(self):
        if self.edad >= 18:
            return True
        else:
            return False

for persona in personas:
    if persona.es_mayor_de_edad():
        print(f"{persona.nombre} es mayor de edad.")
    else:
        print(f"{persona.nombre} es menor de edad.")


# Ejercicio 15: Clase Producto y datos decimales (float)
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

productos = []
while True:
    nombre = input("Ingrese nombre del producto (o 'fin' para salir): ")
    if nombre.lower() == "fin":
        break
    precio = float(input("Ingrese el precio: "))
    productos.append(Producto(nombre, precio))

for prod in productos:
    print(f"Producto: {prod.nombre} - Precio: ${prod.precio}")


# Ejercicio 16: Método para aplicar descuento
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def aplicar_descuento(self, porcentaje):
        descuento = self.precio * porcentaje / 100
        self.precio = self.precio - descuento

prod_ejemplo = Producto("Notebook", 100000.0)
prod_ejemplo.aplicar_descuento(15)
print(f"{prod_ejemplo.nombre} con descuento: ${prod_ejemplo.precio}")


# ================================================================
# BLOQUE 3: CLASES CUENTABANCARIA Y ALUMNO (Ejercicios 17 al 22)
# ================================================================

# Ejercicio 17: Clase CuentaBancaria
class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

mi_cuenta = CuentaBancaria("Soledad Barrios", 500000)
print(f"Titular: {mi_cuenta.titular} - Saldo inicial: ${mi_cuenta.saldo}")


# Ejercicio 18: Depositar dinero
class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, cantidad):
        self.saldo = self.saldo + cantidad

mi_cuenta = CuentaBancaria("Soledad Barrios", 500000)
mi_cuenta.depositar(50000)
print(f"Saldo tras depósito: ${mi_cuenta.saldo}")


# Ejercicio 19: Retirar dinero con validación
class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, cantidad):
        self.saldo = self.saldo + cantidad

    def retirar(self, cantidad):
        if self.saldo >= cantidad:
            self.saldo = self.saldo - cantidad
            print(f"Retiro exitoso. Nuevo saldo: ${self.saldo}")
        else:
            print("Error: Fondos insuficientes.")

mi_cuenta = CuentaBancaria("Soledad Barrios", 500000)
mi_cuenta.retirar(200000)
mi_cuenta.retirar(400000)


# Ejercicio 20: Clase Alumno y listas vacías
class Alumno:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)

alumno_1 = Alumno("Daniel Guarna")
alumno_1.agregar_nota(8)
alumno_1.agregar_nota(9)
alumno_1.agregar_nota(10)


# Ejercicio 21
class Alumno:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def calcular_promedio(self):
        if len(self.notas) == 0:
            return 0
        suma = 0
        for nota in self.notas:
            suma = suma + nota
        return suma / len(self.notas)

alumno_1 = Alumno("Daniel Guarna")
alumno_1.agregar_nota(8)
alumno_1.agregar_nota(9)
alumno_1.agregar_nota(10)
print(f"Promedio de {alumno_1.nombre}: {alumno_1.calcular_promedio()}")


# Ejercicio 22
alumnos = []
while True:
    nombre_alumno = input("Ingrese nombre del alumno (o 'fin' para terminar): ")
    if nombre_alumno.lower() == "fin":
        break
    nuevo_alumno = Alumno(nombre_alumno)
    alumnos.append(nuevo_alumno)

for al in alumnos:
    print("Alumno registrado:", al.nombre)


# Ejercicio 23
class Mascota:
    def __init__(self, nombre, especie, energia):
        self.nombre = nombre
        self.especie = especie
        self.energia = energia

    def jugar(self):
        if self.energia >= 10:
            self.energia = self.energia - 10
            print(f"{self.nombre} jugó. Energía restante: {self.energia}")
        else:
            print(f"{self.nombre} está muy cansada para jugar.")

mi_mascota = Mascota("China", "Gato", 25)
mi_mascota.jugar()


# Ejercicio 24
class Mascota:
    def __init__(self, nombre, especie, energia):
        self.nombre = nombre
        self.especie = especie
        self.energia = energia

    def jugar(self):
        if self.energia >= 10:
            self.energia = self.energia - 10
            print(f"{self.nombre} jugó. Energía restante: {self.energia}")
        else:
            print(f"{self.nombre} está muy cansada para jugar.")

    def dormir(self, energia_recuperada):
        self.energia = self.energia + energia_recuperada
        print(f"{self.nombre} durmió. Energía actual: {self.energia}")

mi_mascota = Mascota("China", "Gato", 25)
for i in range(3):
    mi_mascota.jugar()
mi_mascota.dormir(20)


# Ejercicio 25
class Auto:
    def __init__(self, marca, modelo, kilometros):
        self.marca = marca
        self.modelo = modelo
        self.kilometros = kilometros

    def avanzar(self, cantidad_km):
        if cantidad_km > 0:
            self.kilometros = self.kilometros + cantidad_km

mi_auto = Auto("Peugeot", "208", 15000)
mi_auto.avanzar(120)
print(f"{mi_auto.marca} {mi_auto.modelo}: {mi_auto.kilometros} km")


# Ejercicio 26
class Auto:
    def __init__(self, marca, modelo, kilometros):
        self.marca = marca
        self.modelo = modelo
        self.kilometros = kilometros

    def tiene_mas_kilometros_que(self, otro_auto):
        return self.kilometros > otro_auto.kilometros

flota = [
    Auto("Peugeot", "208", 15120),
    Auto("Ford", "Focus", 42000),
    Auto("Toyota", "Corolla", 28500)
]

for auto in flota:
    print(f"Auto: {auto.marca} {auto.modelo} - {auto.kilometros} km")


# Ejercicio 27
class Tarea:
    def __init__(self, materia, descripcion):
        self.materia = materia
        self.descripcion = descripcion
        self.completada = False

    def completar(self):
        self.completada = True

tarea_1 = Tarea("Programación Python", "Resolver guía de POO")
tarea_1.completar()


# Ejercicio 28
class Tarea:
    def __init__(self, materia, descripcion):
        self.materia = materia
        self.descripcion = descripcion
        self.completada = False

    def completar(self):
        self.completada = True

    def obtener_estado(self):
        if self.completada:
            return "Completada"
        else:
            return "Pendiente"

t1 = Tarea("Lógica", "Tablas de verdad")
t2 = Tarea("Programación Python", "Ejercicios 1 al 30")
t3 = Tarea("Bases de Datos", "Modelo entidad-relación")
t2.completar()

for t in [t1, t2, t3]:
    print(f"{t.materia}: {t.descripcion} -> [{t.obtener_estado()}]")


# Ejercicio 29
class Cancion:
    def __init__(self, titulo, artista, duracion):
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

    def es_larga(self):
        return self.duracion > 300

canciones = [
    Cancion("Livin' on a Prayer", "Bon Jovi", 249),
    Cancion("November Rain", "Guns N' Roses", 537),
    Cancion("Pour Some Sugar on Me", "Def Leppard", 267)
]

for cancion in canciones:
    if cancion.es_larga():
        print(f"Canción larga: {cancion.titulo} - {cancion.artista} ({cancion.duracion}s)")


# Ejercicio 30
class Playlist:
    def __init__(self, nombre):
        self.nombre = nombre
        self.canciones = []

    def agregar_cancion(self, cancion):
        self.canciones.append(cancion)

mi_playlist = Playlist("Mi Rock Favorito")
for c in canciones:
    mi_playlist.agregar_cancion(c)

print(f"Playlist: {mi_playlist.nombre}")
for cancion in mi_playlist.canciones:
    print("-", cancion.titulo)



