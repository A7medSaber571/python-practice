def calculate ( num1 , num2 , operation = '+') :

    if type(num1) !=int or type(num2) != int :
        print (" number only ")

    elif operation not in ['+' , '*' , '-'] :
        print (" invalid operation \n only  { +  , -  , * }")


    else :

        if operation == '+':
            return f"{num1} {operation} {num2} = {num1+num2}"
        elif operation == '-'   :
            return(f"{num1} {operation} {num2} = {num1-num2}")
        elif operation == '*'   :
            return(f"{num1} {operation} {num2} = {num1*num2}")
       

# Tests
print(calculate(10, 20)) # 30
print(calculate(10, 20, '+')) # 30
print(calculate(10, 20, "+")) # 30
print(calculate(10, 20, "+")) # 30

print(calculate(10, 20, "-")) # -10
print(calculate(10, 20, "-")) # -10

print(calculate(10, 20, "*")) # 200
print(calculate(10, 20, "*")) # 200