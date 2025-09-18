def is_open(current_state):
    if current_state:
        return 'sim'
    else:
        return 'não'


def apply_discount(price, discount):
    return price - (price*discount/100)
    

restaurant_name = '12 horas'
tables = 7
average_price = 27.90
current_state = False

print(f'Nome do estabelecimento: {restaurant_name}')
print(f'Número de mesas disponíveis: {tables}')
print(f'Média de preço gasto: R$ {average_price}')
print(f'Está aberto? {is_open(current_state)}')

bill = 35.00
tip = 0.1
bill_total = bill + bill*tip

print(f'Conta: R$ {bill:.2f} \nGorgeta: {tip*100:.0f}%\nValor Total: R$ {bill_total:.2f}')

count = 1
for num in range(1, 11):
    print(f'Numero: {count}')
    count += 1
    
print(f'Preço com 10% de desconto: R$ {apply_discount(100, 25)}')


menu_data = {"Marmitex P" : 20.0, 
             "Marmitex M" : 25.0,
             "Marmitex G" : 30.0
}

print(f'Preço da M: R$ {menu_data["Marmitex M"]:.2f}')
print(menu_data)
