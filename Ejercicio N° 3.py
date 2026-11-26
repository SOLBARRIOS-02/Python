"""
Ejercicio:
Crear una lista de números, recorrerla con un for, sumar todos sus elementos y mostrar el resultado final en pantalla.
Aprendí que puedo usar una variable acumuladora con cualquier nombre.
"""
numeros = [5, 10, 15, 20, 25]  # Lista con cinco números
suma = 0  # Variable acumuladora
for numero in numeros:
    suma = suma + numero
print(suma)
