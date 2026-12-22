# Input
friends = ["Mohamed", "Shady", "ahmed", "eman", "Sherif"]

# # Needed Output
# "Mohamed"
# "Shady"
# "Sherif"
# "Friends Printed And Ignored Names Count Is 2"
# print ("ahmd".islower())

len_frinds = len(friends)
counter =  0 
numberofsmall = 0 
while counter < len_frinds :
    
    if  friends[counter].islower() :
        numberofsmall += 1


    else :
        print(friends[counter]) 

    counter +=1    

print (f"Friends Printed And Ignored Names Count Is {numberofsmall}")