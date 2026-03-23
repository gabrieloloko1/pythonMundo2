soma = 0  # acumulador para somar todas as idades
maiorIdade = 0  # guarda a maior idade encontrada entre os homens
nomeH = ""  # guarda o nome do homem mais velho
mulher = 0  # contador de mulheres com menos de 20 anos

for _ in range (4):  # repete 4 vezes para ler os dados de 4 pessoas
    nome = str(input('Digite o nome: ')) 
    idade = int(input('Digite a idade: '))
    sexo = str(input('Digite o sexo: ')).upper()  # .upper() garante que a letra fique maiúscula

    soma += idade  # adiciona a idade atual na soma total

    if sexo == "H" and idade > maiorIdade:  # verifica se é homem e se é o mais velho até agora
        maiorIdade = idade  # atualiza a maior idade encontrada
        nomeH = nome  # guarda o nome correspondente ao homem mais velho

    if sexo == "M" and idade < 20:  # verifica se é mulher e tem menos de 20 anos
        mulher += 1  # aumenta o contador

media = soma / 4  # calcula a média das idades

print ('A média de idade {}. O homem mais velho {}, tem {} anos. Total de mulheres com menos de 20 anos {}'.format(media, nomeH, maiorIdade, mulher))  # mostra os resultados