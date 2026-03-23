numero = media = maior = menor = soma = contador =0
usuario = ''

while usuario != 'N':
    numero = int(input('Digite o numero: '))
    soma += numero
    contador +=1
    
    if contador == 1:
        maior = numero
        menor = numero
    else:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
    

    
    usuario = str(input('Você deseja continuar ? [S/N]')).upper()

media = soma / contador
print('A média entre todos foi {:.2f}. O maior numero foi {}. O menor numero foi {}'.format(media, maior, menor))

# 🧠 EXPLICAÇÃO IMPORTANTE:
# Esse "if contador == 1" serve para tratar o PRIMEIRO número digitado.
# Na primeira vez que o loop roda, ainda não existe um valor de referência
# para saber qual é o maior ou o menor número.
#
# Então o programa faz:
# → maior = numero
# → menor = numero
#
# Ou seja: o primeiro número vira a base de comparação.
#
# A partir da segunda vez (quando contador > 1), o código entra no "else"
# e começa a comparar normalmente:
# → se o número for maior que o atual "maior", ele substitui
# → se o número for menor que o atual "menor", ele substitui
#
# Isso evita erros como começar com menor = 0, que quebraria a lógica.
#
# 💡 RESUMO:
# Primeiro número → define a base
# Restante → apenas compara