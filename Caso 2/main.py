# main.py
from modelo.pila import Pila
from modelo.cola import Cola

print("=" * 50)
print("   TAD PILA — Comportamiento LIFO")
print("=" * 50)

pila = Pila()
pila.push("A")
pila.push("B")
pila.push("C")

print(f"Pila inicial:     {pila}")
print(f"Tope (top):       {pila.top()}")
print(f"Extrae (pop):     {pila.pop()}")
print(f"Pila luego pop:   {pila}")
print(f"Tamaño (size):    {pila.size()}")
print(f"¿Vacía?:          {pila.isEmpty()}")

pila2 = Pila()
pila2.push("X")
pila2.push("Y")
pila.pushAll(pila2)
print(f"Luego pushAll:    {pila}")

invertida = pila.reverse()
print(f"Pila invertida:   {invertida}")

print()
print("=" * 50)
print("   TAD COLA — Comportamiento FIFO")
print("=" * 50)

cola = Cola()
cola.push("A")
cola.push("B")
cola.push("C")

print(f"Cola inicial:     {cola}")
print(f"Frente (top):     {cola.top()}")
print(f"Extrae (pop):     {cola.pop()}")
print(f"Cola luego pop:   {cola}")
print(f"Tamaño (size):    {cola.size()}")
print(f"¿Vacía?:          {cola.isEmpty()}")

cola2 = Cola()
cola2.push("X")
cola2.push("Y")
cola.pushAll(cola2)
print(f"Luego pushAll:    {cola}")

invertida_cola = cola.reverse()
print(f"Cola invertida:   {invertida_cola}")

# --- Prueba del nuevo método 'contiene' ---
print("\n" + "-"*30)
print("PRUEBA: Método contiene")
print("-"*30)

pila_test = Pila()
pila_test.push("Python")
pila_test.push("Java")
pila_test.push("C++")

print(f"Pila actual: {pila_test}")

# Escenario 1: El elemento existe
print(f"¿Contiene 'Java'?: {pila_test.contiene('Java')}") 

# Escenario 2: El elemento NO existe
print(f"¿Contiene 'JavaScript'?: {pila_test.contiene('JavaScript')}")

# Escenario 3: Verificar que la pila sigue intacta (Encapsulamiento)
print(f"Pila después de buscar: {pila_test} (Debe ser igual a la inicial)")

cola_test = Cola()
cola_test.push ("Liria")
cola_test.push ("Cooper")
cola_test.push ("Figo")

print(f"¿Contiene 'Figo'?: {cola_test.contiene('Figo')}")
print(f"¿Contiene 'Jose'?: {cola_test.contiene('Jose')}")
print(f"¿Pila despues de buscar: {cola_test}¨(Debe ser igual)")
