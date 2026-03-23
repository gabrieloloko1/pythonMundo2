numero = int(input('Digite um numero inteiro: '))

a = 0
b = 1
cont = 0

while cont < numero:
    print(a, end=' -> ')
    proximo = a + b
    a = b
    b = proximo
    cont += 1

print ('FIM')