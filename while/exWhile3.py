numero = int(input('Digite o numero para descobrir o seu fatorial: '))
fatorial = 1

while numero > 0:
    fatorial *= numero
    numero -= 1

print(fatorial)