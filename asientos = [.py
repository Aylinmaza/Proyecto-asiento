asientos = [
    ["1", "2", "3", "4"],
    ["5", "6", "7", "8"],
    ["9", "10", "11", "12"]
]

fila = int(input("Ingrese fila (0 a 2): "))
columna = int(input("Ingrese columna (0 a 3): "))

asientos[fila][columna] = "x"
print("\nASIENTO RESERVADO:")
for i in range(3):
    for j in range(4):
        print(asientos[i][j], end=" ")
    print()