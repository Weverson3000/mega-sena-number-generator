import random

# lista de números já sorteados na Mega-Sena
sorteados = [3, 5, 11, 20, 30, 40, 50, 59]

# função para verificar se um número é consecutivo a outro na lista
def is_consecutivo(num, lista):
    return num - 1 in lista or num + 1 in lista

# função para verificar se há sequências mesmo que intercaladas na lista
def has_sequencia(lista):
    for i in range(len(lista) - 5):
        if lista[i+1] == lista[i] + 2 and lista[i+2] == lista[i] + 4 \
           and lista[i+3] == lista[i] + 6 and lista[i+4] == lista[i] + 8 \
           and lista[i+5] == lista[i] + 10:
            return True
    return False

# loop para gerar números aleatórios e verificar se são válidos
while True:
    numeros = []
    for i in range(6):
        num = random.randint(1, 60)
        while num in sorteados or is_consecutivo(num, numeros):
            num = random.randint(1, 60)
        numeros.append(num)
    if not has_sequencia(numeros):
        break

# imprimir os números sorteados
print(numeros)
