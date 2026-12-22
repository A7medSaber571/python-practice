# Calculator ====+++=+==++===++==+===
print("+=" * 40)
print("Calculator ====+++=+==++===++==+===")
print("+=" * 40)
while True :
    try :
        num1 = int(input("enter the first number :").strip())
        operation = input("chose your operation :  +    -    *    /    %   \n").strip()
        num2 = int(input("enter the second number :").strip())
    except ValueError :
        print("numbers only")
        continue

    if operation in ['/', '%'] and num2 == 0 :
        print("can not divide by zero")
    elif operation == '+':
        print(f"{num1} {operation} {num2} = {num1+num2}")
    elif operation == '-'   :
        print(f"{num1} {operation} {num2} = {num1-num2}")
    elif operation == '*'   :
        print(f"{num1} {operation} {num2} = {num1*num2}")   
    elif operation == '/'   :
        print(f"{num1} {operation} {num2} = {num1/num2}")
    elif operation == '%'   :
        print(f"{num1} {operation} {num2} = {num1%num2}")
    else :
        print("chosen wrong ")
    repeat = input (" Again ?  Y/N ").strip().lower()
    if repeat == 'n':
        break



