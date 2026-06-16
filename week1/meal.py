def main():
    t=input('Whats the time?: ')

    if 7<=convert(t)<=8:
        print('Breakfast Time')
    elif 12<=convert(t)<=13:
        print('Lunch Time')
    elif 18<=convert(t)<=19:
        print('Dinner Time')

def convert(time):
    if time.endswith('p.m.'):
        time=time.strip('p.m.')
        t1,t2=(time.split(':'))
        t1=float(t1)
        t2=float(t2)
        if t1==12:
            return(t1+(t2/60))
        else:
            return(12+t1+(t2/60))
    
    elif time.endswith('a.m.'):
        time=time.strip('a.m.')
        t1,t2=(time.split(':'))
        t1=float(t1)
        t2=float(t2)
        return(t1+(t2/60))

    else:
        t1,t2=(time.split(':'))
        t1=float(t1)
        t2=float(t2)
        return(t1+(t2/60))


#if __name__ == "__main__":
main()
