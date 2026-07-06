lista = []

cantidad = int(input("introduzca la cantidad de elementos a agregar"))
contador = 0
while contador<cantidad:
    contador+= 1
    usuario = input("Agregue su elemento string")
    lista.append(usuario)

print(lista)

elimination = int(input("Cuantos elementos desea eliminar?"))
for i in range(elimination):
    elemento = input("Introduzca el nombre correctamente de su elemento a eliminar")
    lista.remove(elemento)

print(lista)