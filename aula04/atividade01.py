# Se o valor da compra for igual ou maior a R$ 250,00, desconto de 16%. Caso contrário, perde o desconto.

valor_compra = float(input('Digite o valor da sua compra: '))

desconto = valor_compra * 0.84

# valor_pagar = valor_compra - desconto

if valor_compra >= 250.0:
    print(f'O valor da sua compra com desconto é de: {desconto}')
else:
    print(f'O valor da compra sem o desconto é de: {valor_compra}')