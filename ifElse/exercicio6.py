ano = int(input('Digite o ano que você nasceu: '))

categoria = 2026 - ano

if categoria <= 9:
    print('MIRIM')
elif 10 <= categoria <= 14:
    print('INFANTIL')
elif 15 <= categoria <= 19:
    print('JUNIOR')
elif categoria == 20:
    print('SÊNIOR')
elif categoria > 20:
    print('MASTER')