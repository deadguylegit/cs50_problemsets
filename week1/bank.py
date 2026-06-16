greet=input("Let's start with a greeting: ").strip().lower()

if greet.startswith('hello',0,6):
    print('$0')

elif greet.startswith('h'):
    print('$20')

else:
    print('$100')