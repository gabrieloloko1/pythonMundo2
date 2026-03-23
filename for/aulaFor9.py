menor = 0
maior = 0
for c in range (1, 7 + 1):
    idade = int(input('Quantos anos voce tem ? '))
    
    if idade >= 18:
        maior += 1
    else:
        menor +=1

print ('São {} pessoas maiores de idade. E {} menores de idade'.format(maior, menor))