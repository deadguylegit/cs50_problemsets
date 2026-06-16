accepted=[5,10,25]
owe=50
print(f'Amount Due: {owe}')

while owe>0:
    coin=int(input('Insert coin: '))
             
    if coin in accepted:
        
        owe=owe-coin
        
        if owe<=0:
            print(f'Change Owed: {-1*owe}')
        else:
            print(f'Amount Due: {owe}')
    else:
        print('Coin not accepted.')
        print(f'Amount Due: {owe}')

