soma = contProduto =  barato = contador = 0
nomebarato = ''

while True:
    produto = str(input('Qual o nome do produto ?'))
    preço = float(input('Digite o preço do produto: '))
    contador += 1

    soma += preço

    if preço > 1000:
        contProduto += 1
    

    if contador == 1 or preço < barato :
        barato = preço
        nomebarato = produto


    
    laço = str(input('Deseja continuar ? [S/N]')).strip().upper()
    if laço == 'N':
        print('Finalizando...')
        break

print(f'O total da compra foi R${soma:.2f}')
print(f'Temos {contProduto} produtos custando mais de R$1000.00')
print(f' {nomebarato} foi o produto mais barato custando {barato}')