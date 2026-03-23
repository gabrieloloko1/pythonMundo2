n = 1  # inicializa a variável com qualquer valor diferente de 0 para entrar no while
par = impar = 0  # cria dois contadores: um para pares e outro para ímpares

while n != 0:  # o loop vai rodar enquanto o usuário NÃO digitar 0
    n = int(input('Digite um valor: '))  # pede um número ao usuário

    if n != 0:  # garante que o 0 (valor de parada) não seja contado
        if n % 2 == 0:  # verifica se o número é par (resto da divisão por 2 é 0)
            par += 1  # soma +1 no contador de números pares
        else:
            impar +=1  # caso contrário, soma +1 no contador de ímpares

# quando o usuário digita 0, o while termina e chega aqui
print ('Você digitou {} numeros pares e {} numeros impares!'.format(par, impar))
# mostra o total de pares e ímpares digitados