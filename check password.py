tries = 4 

mainpassword = "1234"

inputpass = input(" enter your password : \n")

while inputpass != mainpassword :

    if tries == 0 :
        print("all tries Is Finished .")
        break

    tries -= 1
    print(f"wrong password ,{'last' if tries == 0 else tries} Chance Left ")
    inputpass = input(" enter your password : \n")

else :
    print("correct password ")
