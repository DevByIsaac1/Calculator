def add(numb1, numb2):
    return (numb1 + numb2)

def subtract(numb1, numb2):
    return (numb1 - numb2)

def multiply(numb1, numb2):
    return (numb1 * numb2)

def divide(numb1, numb2):
    if numb2 == 0:
        return('cannot divide by 0!')
    return (numb1 / numb2)

while True:

    print('\nWelcome!\nQuadratic or Normal?')
    mode = input().lower()
    if mode == 'quadratic':
        a = float(input('What is the value of a?: '))
        b = float(input('What is the value of b?: '))
        c = float(input('What is the value of c?: '))
        
        discriminant = (b ** 2 - 4 * a * c)
        if discriminant < 0:
            print('No real solutions.')
            print('Try again? (Yes/No)')
            choice = input()
            if choice == 'yes':
                continue
            elif choice == 'no':
                break
            
        else:
            x1 = (-b + discriminant ** 0.5) / (2 * a)
            x2 = (-b - discriminant ** 0.5) / (2 * a)
            print(f'{-b} + {discriminant ** 0.5} / {2 * a}')
            print(f'{-b} - {discriminant ** 0.5} / {2 * a}')
            print('x1 =',(round(x1, 2)))
            print('x2 =',(round(x2, 2)))
            print('Try again? (Yes/No)')
            choice2 = input()
            if choice2 == 'yes':
                continue
            elif choice2 == 'no':
                break
            
        
    elif mode == 'normal':
        numb1 = float(input('What is the first number?: '))
        numb2 = float(input('What is the second number?: '))
        operation = input('Choose an operation, Add(+), Subtract(-), Multiply(*), or Divide(/): ').lower()
    
        if operation == 'add' or operation == '+':
            print(f'{numb1} + {numb2} = {numb1 + numb2}')

        elif operation == 'subtract' or operation == '-':
            print(f'{numb1} - {numb2} = {numb1 - numb2}')

        elif operation == 'multiply' or operation == '*':
            print(f'{numb1} * {numb2} = {numb1 * numb2}')
    
        elif operation == 'divide' or operation == '/':
            print(f'{numb1} / {numb2} = {numb1 / numb2}')

        else:
            print('Invalid Operation.\n Try again?  (Yes / no) ')
            answer = input().lower()
            if answer == 'yes':
                continue
            elif answer == 'no':
                break
    else:
        print('Invalid Choice')
        continue