from time import sleep


maior = homem = mulher = 0

while True:
    idade = int(input('Digite a idade: '))
    sexo = ' '
    while sexo not in 'HM':
        sexo = str(input('Digite o sexo: [H/M] ')).upper().strip()[0]

    if idade > 18:
        maior += 1
    
    if sexo == 'H':
        homem += 1
    
    if sexo == 'M' and idade < 20:
        mulher += 1
    while programa not in 'SN':
        programa = str(input('Você deseja continuar ? [S/N]')).upper().strip()
    if programa == 'N':
        print('Finalizando... ')
        break
    sleep(1)

print(f'Total de pessoas com mais de 18 anos: {maior}')
print(f'Ao todo temos {homem} homens cadastrados.')
print(f'E temos {mulher} mulheres com menos de 20 anos.')
