def elemento_mais_frequente(A, n):

    contagem = [0] * (4*n + 1)

    for i in range(n):
        contagem[A[i]] += 1
    
    max_freq = contagem[0]
    elemento = 0
    
    for i in range(1, 4*n + 1):
        if contagem[i] > max_freq:
            max_freq = contagem[i]
            elemento = i
    
    iguais = True
    primeira_freq = contagem[A[0]]
    
    for i in range(n):
        if contagem[A[i]] != primeira_freq:
            iguais = False
            break
    
    if iguais:
        print("todos valores mostram a mesma frequência")
    else:
        print("valor com maior frequência:", elemento)
        print("frequência:", max_freq)

n = int(input("digite n: "))

entrada = input("insira os valores do vetor separados por espaço: ")
valores = entrada.split()

A = []

for v in valores:
    num = int(v)
    if num < 0 or num > 4*n:
        print("valor fora do intervalo [0, 4n]")
        exit()
    A.append(num)

if len(A) != n:
    print("Quantidade de valores diferente de n")
else:
    elemento_mais_frequente(A, n)