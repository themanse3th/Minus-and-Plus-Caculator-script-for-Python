operator = input('Pick an operator (+ -): ')
    print('That is not a valid operator ')
num1 = float(input('Enter the 1st number: '))
num2 = float(input('Enter the 2nd number: '))
if operator == '+':
    result = num1 + num2
    print(result)
    if operator == '-':
        print(result)
        result = num1 - num2