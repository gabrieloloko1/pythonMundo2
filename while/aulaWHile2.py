# Variáveis iniciais
num1 = 0
num2 = 0
contador = 0  # conta quantas operações foram feitas

while True:  # loop infinito
    
    print('\n--- MENU ---')
    print('[1] Somar')
    print('[2] Multiplicar')
    print('[3] Maior')
    print('[4] Novos números')
    print('[5] Sair')
    
    escolha = input('Escolha uma opção: ')
    
    if escolha == '1':
        print('Soma:', num1 + num2)
        contador += 1  # conta operação
    
    elif escolha == '2':
        print('Multiplicação:', num1 * num2)
        contador += 1
    
    elif escolha == '3':
        if num1 > num2:
            print('Maior:', num1)
        elif num2 > num1:
            print('Maior:', num2)
        else:
            print('Os números são iguais')
        contador += 1
    
    elif escolha == '4':
        num1 = int(input('Digite o primeiro número: '))
        num2 = int(input('Digite o segundo número: '))
        print('Valores atualizados!')
    
    elif escolha == '5':
        print('Saindo do programa...')
        break  # encerra o loop
    
    else:
        print('Opção inválida!')

# fora do while
print(f'Você realizou {contador} operações!')


# 🧠 EXPLICAÇÃO DO CÓDIGO (MODELO DE MENU COM WHILE TRUE + CONTADOR)

# 🔁 while True:
# Cria um loop infinito. O programa só vai parar quando encontrar um "break".
# Esse padrão é muito usado em menus e sistemas.

# 📋 MENU:
# A cada repetição do loop, o programa mostra as opções para o usuário escolher.
# Depois disso, ele lê a escolha com input().

# 🔀 if / elif:
# Cada opção do menu executa uma ação diferente:
# [1] Soma os dois números
# [2] Multiplica os dois números
# [3] Mostra qual número é maior
# [4] Permite digitar novos números
# [5] Sai do programa (usando break)

# 🧮 CONTADOR:
# A variável "contador" começa em 0.
# Toda vez que o usuário escolhe uma operação (1, 2 ou 3), fazemos:
# contador += 1
# Isso serve para contar quantas operações foram realizadas.

# ⚠️ IMPORTANTE:
# O contador NÃO é incrementado na opção 4 (novos números),
# porque não é uma operação, apenas atualização de dados.

# ❌ OPÇÃO INVÁLIDA:
# Se o usuário digitar algo diferente de 1 a 5,
# o programa mostra "Opção inválida!" e volta para o menu.

# 🛑 BREAK:
# Quando o usuário escolhe a opção 5,
# o "break" encerra o loop e o programa continua fora do while.

# 📊 FINAL:
# Após sair do loop, o programa mostra quantas operações foram feitas:
# "Você realizou X operações!"

# 💡 RESUMO GERAL:
# while True → mantém o programa rodando
# if/elif → controla as escolhas
# contador → registra quantas ações foram feitas
# break → encerra o programa