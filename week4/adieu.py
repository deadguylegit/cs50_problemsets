names=[]

while True:
    try:
        names.append(input('Name: '))
    except EOFError:
        print()
        break

def adieu(list):
    if len(list)>=3:
        print('Adieu, adieu, to ',', '.join(list[0:-1]), f', and {list[-1]}',sep='')

    if len(list)==1:
        print(f'Adieu, adieu, to {list[0]}')

    if len(list)==2:
        print(f'Adieu, adieu, to {list[0]} and {list[1]}')


adieu(names)