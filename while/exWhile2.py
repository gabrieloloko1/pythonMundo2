from time import sleep
num1 = int(input('Digite um valor: '))
num2 = int(input('Digite outro valor: '))
escolha = 0

while escolha != 5:
    escolha = int(input('Escolha a operação:\n [1]- SOMAR\n [2]- MULTIPLICAR \n [3]- MAIOR\n [4]- NOVOS NUMEROS\n [5]- SAIR DO PROGRAMA\n'))
    if escolha == 1:
        soma = num1 + num2
        print('A soma entre {} + {} é {}'.format(num1, num2, soma))
    if escolha == 2:
        mult = num1 * num2
        print('O resultado de {} x {} é {}'.format(num1, num2, mult))
    if escolha == 3:
        if num1 < num2:
            maior = num2
            print("O maior é ", maior)
        else:
            maior = num1
            print('O maior é ', maior)
    if escolha == 4:
        print('Informe os numeros novamente: ')
        num1 = int(input('Digite um novo valor: '))
        num2 = int(input('Digite outro valor: '))
    if escolha == 5:
        print('FINALIZANDO...')
    else:
        print('OPÇÃO INVALIDA')
    print('=-=' * 10)
    sleep(2)

    