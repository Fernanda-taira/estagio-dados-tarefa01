vendas = [120, 250, 90, 300, 180, 75, 200, 150]
soma = vendas[0]+vendas[2]+vendas[3]+vendas[4]+vendas[5]+vendas[6]+vendas[7]
quantidade=int(input('Quantas vendas tiveram?'))
média= soma/quantidade
print('A soma total de vendas é:', soma)

print('O maior valor de venda foi R$:',max(vendas))
print('O menos valor de venda foi R$:',min(vendas))

print('A média de vendas é:',média)
contador=0

for venda in vendas:
    if venda > média:
        contador+=1

print('Vendas acima da média:',contador)



