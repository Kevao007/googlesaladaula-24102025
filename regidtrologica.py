# Criação da matriz 3x3
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

soma_pares = 0
soma_terceira_coluna = 0
maior_segunda_linha = 0

# Preenchendo a matriz com valores digitados
for i in range(3):
    for j in range(3):
        matriz[i][j] = int(input(f"Digite um valor para [{i}, {j}]: "))

# Mostrando a matriz formatada
print("\nMatriz 3x3:")
for i in range(3):
    for j in range(3):
        print(f"[{matriz[i][j]:^5}]", end=" ")
    print()

# A) Soma dos valores pares
for i in range(3):
    for j in range(3):
        if matriz[i][j] % 2 == 0:
            soma_pares += matriz[i][j]

# B) Soma dos valores da terceira coluna
for i in range(3):
    soma_terceira_coluna += matriz[i][2]

# C) Maior valor da segunda linha
maior_segunda_linha = max(matriz[1])

# Resultados
print(f"\nA) Soma dos valores pares: {soma_pares}")
print(f"B) Soma dos valores da terceira coluna: {soma_terceira_coluna}")
print(f"C) Maior valor da segunda linha: {maior_segunda_linha}")

#Pontos positivos:

#Código funciona corretamente.
#estrutura simples e fácil de entender.
#Sugestões de melhoria:
#Separar em funções para organizar melhor.
#Usar list comprehension para simplificar algumas partes.
#Adicionar comentários explicativos.
#Conclusão: O programa está bom
