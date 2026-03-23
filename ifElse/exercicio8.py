peso = float(input('Digite o seu peso: '))
altura = float(input('Digite sua altura: '))

imc = peso / (altura * altura)

if imc < 18.5:
    print('Seu imc é {:.2f} \nabaixo do peso'.format(imc))
elif 18.5 <= imc <= 25 :
    print('Seu imc é {:.2f} \nPeso ideal'.format(imc))
elif 25 <= imc <= 30:
    print('Seu imc é {:.2f} \nSobrepeso'.format(imc))
elif 30<= imc <= 40 :
    print('Seu imc é {:.2f} \nObesidade'.format(imc))
else: 
    print('Seu imc é {:.2f} \nObesidade mórbida'.format(imc))