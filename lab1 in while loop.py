num = int (input("enter your number : "))
if num > 5 :

    while num != 1  :
        num -=1
        if num not in [5,6] :   
            print (num)

    print (f"Numbers Printed Successfully.")        


else :
    print(" must your number excced > 5 ")
