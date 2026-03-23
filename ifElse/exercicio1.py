valor = float(input('Qual o valor da casa ? '))
salario = float(input('Qual o valor do seu salário ? '))
anos = int(input('Em quantos anos você pretende pagar ? '))

prestação =  valor / (anos * 12)


if prestação > 0.30 * salario:
    print('Para pagar uma casa de {:.2f} em {} a prestação será de {:.2f}\nFinanciamento negado'.format(valor, anos, prestação))
else:
    print('O valor das parcelas serão de {:.2f}'.format(prestação))