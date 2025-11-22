while True: 
    print('Welcome to my calculator')
    print('Avilable operators is:[+,-,*,/,%,**]')
    num1 = input('Enter your first number: ')
    num1 = int(num1)
    print('choose an operator(+,-,*,/,%,**)')
    oper = input('Enter the operator" ')
    num2 = input('Enter your second number: ')
    num2 = int(num2)
    def sum(x,y):
        return(x+y)
    def sub(x,y):
        return(x-y)
    def mul(x,y):
        return(x*y)
    def div(x,y):
        return(x/y)
    def mod(x,y):
        return(x%y)
    def squ(x):
        return(x**2)
    if oper == '+':
        print(sum(num1,num2))
    elif oper == '-':
        print(sub(num1,num2)) 
    elif oper == '*':
        print( mul(num1,num2))
    elif oper == '/':
        print(div(num1,num2))
    elif oper == '%':
        print(mod(num1,num2))
    elif oper == '**':
        print(squ(num1,num2))
    if oper not in('+','-','*','/','%','**'): 
       print('invalid operator! try again')
    if oper.lower() == 'x':
        print('Exiting calculator... bye!')
        break   
    
         
    
       
                           








