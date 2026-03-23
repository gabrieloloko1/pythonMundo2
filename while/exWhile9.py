soma = cont = 0

while True:
    numero = int(input('Digite o numero: '))
    if numero == 999:
        print('Finalizando...')
        break
    
    soma += numero
    cont +=1
print(f'O total de numeros digitados foi {cont}. E a soma deles foi {soma}')