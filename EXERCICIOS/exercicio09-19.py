from os import system as limptela
limptela('cls')
for i in range(0, 101):
    if i%3 and i%5==0:
        print('FizzBuzz')
    
    elif i%5==0:
        print('Buzz')
    elif i%3==0:
        print('Fizz')