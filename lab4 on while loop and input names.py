my_friends = []
maxfriends = 4
i = 0 
while i < maxfriends :
    namefriend = input ("enter name your friend : ").strip()

    # check name is not upper
    while  namefriend.isupper() :
        print ("Invalid Name ")
        namefriend = input ("enter name your friend  again : ").strip()

    if namefriend.islower():
        my_friends.append( namefriend.capitalize())
        print(f"Friend {namefriend} Added => 1st Letter Become Capital")
        print(f"Names Left in List Is {maxfriends-i-1}")

    else :
        my_friends.append( namefriend.capitalize())
        print(f" Friend {namefriend} Added ")
        print(f"Names Left in List Is {maxfriends-i-1}")
        
    i +=1

print (my_friends)    


