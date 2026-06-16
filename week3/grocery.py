list=[]
while True:
    try:
        item=input('')
        list.append(item)
    except EOFError:
        break
list.sort()

print('')

appeared=[]
for i in list:
    if i in appeared:
        pass
    else:
        appeared.append(i)
        print(list.count(i),i.upper())

