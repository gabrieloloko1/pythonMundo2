numero = int(input('Qual numero você quer converter ?'))
escolha = str(input('Escolha 1 para binario\n 2- octal\n 3- hexadecimal'))

if escolha == '1':
    print('Binário: ', bin(numero)[2:])
elif escolha =='2':
    print('Octal:', oct(numero)[2:])
elif escolha == '3':
    print ('Hexadecimal: ', hex(numero)[2:])
else:
    print ('Opção inválida')
