# Se o valor da compra for igual ou superior a 250,00 e com pagamento a vista, aplicar 16% de desconto. Caso contrário, não aplicar desconto.

valor_compra = float(input('Digite o valor da compra: '))

forma_pagamento = input('Informe a forma de pagamento: ')

desconto = valor_compra * 0.84

if valor_compra >= 250.0 and forma_pagamento == 'a vista':
    print(f'O Valor da sua compra será de: {desconto}')
else:
    print(f'O valor da sua compra será de: {valor_compra}')