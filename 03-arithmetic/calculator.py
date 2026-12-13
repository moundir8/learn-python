try:
    a = float(input('enter the first number:'))
    b = float(input('enter the second number:'))
    print('sum:',a+b)
    print('difference:',a-b)
    print('product:',a*b)
    print('quotient:',a / b)
except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Cannot divide by zero")