
def verifica_soma_dois_anteriores(A):
    n = len(A)
    
    for i in range(2, n):
        for j in range(0, i):
            for k in range(j + 1, i):
                if A[i] == A[j] + A[k]:
                    return True
    return False

entrada = input("coloque os números do vetor separados por espaço: ")
valores = entrada.split()

A = []
for v in valores:
    A.append(int(v))

if verifica_soma_dois_anteriores(A):
    print("Existe um elemento que é a soma de dois anteriores.")
else:
    print("Nenhum elemento é a soma de dois anteriores.")