str=input('Whats your input in camel case? ')

for _ in str:
    if _.isupper()==True:
        str=str.replace(_,'_'+_.lower())
        
print (str)