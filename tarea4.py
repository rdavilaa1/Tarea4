import csv
import os

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None
        self.altura = 1


class AVL:
    def __init__(self):
        self.raiz = None
    def altura(self, nodo):
        return nodo.altura if nodo else 0

    def balance(self, nodo):
        return self.altura(nodo.izq) - self.altura(nodo.der) if nodo else 0

    def actualizar_altura(self, nodo):
        nodo.altura = 1 + max(self.altura(nodo.izq), self.altura(nodo.der))

    # ROTACIONES
    def rotar_derecha(self, y):
        x = y.izq
        T2 = x.der

        x.der = y
        y.izq = T2

        self.actualizar_altura(y)
        self.actualizar_altura(x)

        return x

    def rotar_izquierda(self, x):
        y = x.der
        T2 = y.izq

        y.izq = x
        x.der = T2

        self.actualizar_altura(x)
        self.actualizar_altura(y)

        return y

    # INSERTAR
    def insertar(self, nodo, valor):
        if not nodo:
            return Nodo(valor)

        if valor < nodo.valor:
            nodo.izq = self.insertar(nodo.izq, valor)
        elif valor > nodo.valor:
            nodo.der = self.insertar(nodo.der, valor)
        else:
            return nodo

        self.actualizar_altura(nodo)
        balance = self.balance(nodo)

        # Rotaciones
        if balance > 1 and valor < nodo.izq.valor:
            return self.rotar_derecha(nodo)

        if balance < -1 and valor > nodo.der.valor:
            return self.rotar_izquierda(nodo)

        if balance > 1 and valor > nodo.izq.valor:
            nodo.izq = self.rotar_izquierda(nodo.izq)
            return self.rotar_derecha(nodo)

        if balance < -1 and valor < nodo.der.valor:
            nodo.der = self.rotar_derecha(nodo.der)
            return self.rotar_izquierda(nodo)

        return nodo

    # BUSCAR
    def buscar(self, nodo, valor):
        if not nodo:
            return False
        if valor == nodo.valor:
            return True
        elif valor < nodo.valor:
            return self.buscar(nodo.izq, valor)
        else:
            return self.buscar(nodo.der, valor)

    #vALOR MINIMO

    def min_valor(self, nodo):
        while nodo.izq:
            nodo = nodo.izq
        return nodo
    
    # ELIMINAR
    def eliminar(self, nodo, valor):
        if not nodo:
            return nodo

        if valor < nodo.valor:
            nodo.izq = self.eliminar(nodo.izq, valor)
        elif valor > nodo.valor:
            nodo.der = self.eliminar(nodo.der, valor)
        else:
            if not nodo.izq:
                return nodo.der
            elif not nodo.der:
                return nodo.izq

            temp = self.min_valor(nodo.der)
            nodo.valor = temp.valor
            nodo.der = self.eliminar(nodo.der, temp.valor)

        self.actualizar_altura(nodo)
        balance = self.balance(nodo)

        # Rotaciones
        if balance > 1 and self.balance(nodo.izq) >= 0:
            return self.rotar_derecha(nodo)

        if balance > 1 and self.balance(nodo.izq) < 0:
            nodo.izq = self.rotar_izquierda(nodo.izq)
            return self.rotar_derecha(nodo)

        if balance < -1 and self.balance(nodo.der) <= 0:
            return self.rotar_izquierda(nodo)

        if balance < -1 and self.balance(nodo.der) > 0:
            nodo.der = self.rotar_derecha(nodo.der)
            return self.rotar_izquierda(nodo)

        return nodo
    
    # CARGAR CSV
    def cargar_csv(self, archivo):
        try:
            with open(archivo, newline='') as f:
                reader = csv.reader(f)
                for fila in reader:
                    for valor in fila:
                        self.raiz = self.insertar(self.raiz, int(valor))
            print("Datos cargados correctamente.")
        except Exception as e:
            print("Error:", e)

    # GRAPHVIZ
    def generar_dot(self, nodo, archivo="arbol.dot"):
        with open(archivo, "w") as f:
            f.write("digraph AVL {\n")
            self._dot_rec(nodo, f)
            f.write("}\n")

        os.system(f"dot -Tpng {archivo} -o arbol.png")
        print("Imagen generada como arbol.png")

    def _dot_rec(self, nodo, f):
        if nodo:
            if nodo.izq:
                f.write(f"{nodo.valor} -> {nodo.izq.valor};\n")
                self._dot_rec(nodo.izq, f)
            if nodo.der:
                f.write(f"{nodo.valor} -> {nodo.der.valor};\n")
                self._dot_rec(nodo.der, f)

# MENÚ INTERACTIVO
def menu():
    arbol = AVL()

    while True:
        print("\n--- ÁRBOL AVL ---")
        print("1. Insertar")
        print("2. Buscar")
        print("3. Eliminar")
        print("4. Cargar CSV")
        print("5. Graphviz")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            valor = int(input("Ingrese número: "))
            arbol.raiz = arbol.insertar(arbol.raiz, valor)

        elif opcion == "2":
            valor = int(input("Número a buscar: "))
            encontrado = arbol.buscar(arbol.raiz, valor)
            print("Encontrado" if encontrado else "No encontrado")

        elif opcion == "3":
            valor = int(input("Número a eliminar: "))
            arbol.raiz = arbol.eliminar(arbol.raiz, valor)

        elif opcion == "4":
            archivo = input("Ruta del CSV: ")
            arbol.cargar_csv(archivo)

        elif opcion == "5":
            arbol.generar_dot(arbol.raiz)

        elif opcion == "6":
            print("Saliendo...")
            break

        else:
            print("Opción inválida")


if __name__ == "__main__":
    menu()