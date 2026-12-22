def addition (*nums) :
    total = 0
    for num in nums :
       if type(num) == int : 
            if num == 10 :
                continue
            elif num == 5 :
                total -= num 
            else :
                total += num    
       else :
           print ("invalid number")  
    return total                

                


    # Tests
print(addition(10, 20, 30, 10, 15)) # 65
print(addition(10, 20, 30, 10, 15, 5, 100)) # 160