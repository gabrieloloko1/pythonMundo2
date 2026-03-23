usuario = 0
soma = 0
cont = 0

while usuario != 999:
    usuario = int(input('Numero: '))

    if usuario != 999:
        soma += usuario
        cont += 1

print ('A soma dos numeros {}. Foram digitados {} numeros'.format(soma, cont))