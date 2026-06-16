while True:
    try:
        x,y=(input('Fraction: ').split('/'))
        x=int(x)
        y=int(y)
        percent=round(x/y *100)
        if not (x<0 or y<=0 or x>y):
            break
    except (ValueError,ZeroDivisionError):
        pass


if percent<=1:
    print('E')
elif percent>=99:
    print('F')
else:
    print(percent,'%',sep='')