from datetime import date

atual = date.today().year

ano = int(input('Digite seu ano de nascimento'))

idade = ano - atual

print('Quem nasceu em {} tem {} em {}.'.format(ano, idade, atual))

if idade < 18:
    saldo = 18 - idade
    print('Você ainda não precisa se alistar. Faltam {} anos para se alistar'.format(saldo))
elif idade == 18:
    print('Está na hora de alistar')
elif idade > 18:
    saldo = idade - 18
    print('Ja passou do tempo de alistamento. Deveria ter ser alistado ha {} anos'.format(saldo))