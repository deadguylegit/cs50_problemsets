month=[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def numeric_date(i):
    m,d,y=i.split('/')
    y=int(y.strip(' '))
    m=int(m.strip(' '))
    d=int(d.strip(' '))
    return y,m,d

def word_date(i):
    a=i.split(',')
    m,d=a[0].split(' ')
    y=int(a[1].strip(' '))
    m=month.index(m)+1
    d=int(d.strip(' '))
        
    return y,m,d

def main():
    while True:
        date=input('Date: ')

        if '/' in date:
            try:
                y,m,d=numeric_date(date)

                if 0<d<=31 and 1<=m<=12:
                    break
                else:
                    pass
            except ValueError:
                pass

        elif ',' in date:
            try:
                y,m,d=word_date(date)

                if 0<d<=31 and 1<=m<=12:
                    break
                else:
                    pass
            except ValueError:
                pass

    print(f'{y}-{m:02}-{d:02}')


main()
