def normal():
    def add(numb1, numb2):
        return numb1 + numb2
    def subtract(numb1, numb2):
        return numb1 - numb2
    def multiply(numb1, numb2):
        return numb1 * numb2
    def divide(numb1, numb2):
        if numb2 == 0:
            print('Cannot divide by zero')
        else:
            return numb1 / numb2
    
    numb1 = float(input('What is the first number?: '))
    numb2 = float(input('What is the second number?: '))
    operation = input('Choose Operation\nAdd(+), Subtract(-), Multiply(*), or Divide(/): ').lower()
    
    if operation == 'add' or operation == '+':
        print(add(numb1, numb2))
    elif operation == 'subtract' or operation == '-':
        print(subtract(numb1, numb2))
    elif operation == 'multiply' or operation == '*':
        print(multiply(numb1, numb2))
    elif operation == 'divide' or operation == '/':
        print(divide(numb1, numb2))
    else: 
        print('Invalid Operation')
        
def quadratic():
    a = float(input('What is the value of a?: '))
    b = float(input('What is the vallue of b?: '))
    c = float(input('What is the value of c?: '))
    
    discriminant = b ** 2 - 4 * a * c
    
    if discriminant < 0:
        print('No real solutions')
        return
    else:
        x1 = (-b + discriminant ** 0.5) / (2 * a)
        x2 = (-b - discriminant ** 0.5) / (2 * a)
        
        print('x1 =', (round(x1, 2)))
        print('x2 =', (round(x2, 2)))
        
def simultaneous():
    print('For x')
    a1 = float(input('What is the value of a1?: '))
    b1 = float(input('What is the value of b1?: '))
    c1 = float(input('What is the value of c1?: '))
    
    print('For y')
    a2 = float(input('What is the value of a2?: '))
    b2 = float(input('What is the value of b2?: '))
    c2 = float(input('What is the value of c2?: '))
    
    determinant = a1 * b2 - a2 * b1
    
    if determinant == 0:
        print('No unique solutions')
    else:
        x = (c1 * b2 - c2 * b1) / determinant
        y = (a1 * c2 - a2 * c1) / determinant
        print('x =', (round(x, 2)))
        print('y =', (round(y, 2)))
        
def calculator():
    while True:
        try:
            mode = input('Welcome!\nWhat mode would you like to use?\nQuadratic, Simultaneous or Normal calculator?: ').lower()
            if mode == 'quadratic':
                quadratic()
            elif mode == 'simultaneous':
                simultaneous()
            elif mode == 'normal':
                normal()
            else:
                raise ValueError
        except ValueError:
            print('Invalid input!')
        except ZeroDivisionError:
            print('cannot divide by zero')
            
        choice = input('Try again? (yes/no): ').lower()
        if choice == 'no':
            break
calculator()