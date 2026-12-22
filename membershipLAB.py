

admins = ["Ahmed" , "Saber" , "Doaa"]

name = input("ENter your name : ? ").strip().capitalize()

if name in admins :
    print(f"welcom {name} you are admin ")

    while True :
        option = input(" Do you wnat Delete or update your name ?:").strip().capitalize()
        if option == "Delete" or option == 'D' :
            admins.remove(name)
            print("you are deleted ")
            print(admins)
            break

        elif option == 'Update' or option == 'U':
            Newname = input ("what\'s your New Name ? :").strip().capitalize()
            admins[admins.index(name)] = Newname
            print("you are Updated ")
            print(admins)
            break
        else :
            print("wrong chose ")




else :

    print(" you are not  admin ")
    while True :

        option = input(" Do you wnat add your name Y/N ?:").strip().capitalize()
        if option == 'Y' :
            admins.append(name)
            print("your added ")
            break
        elif option == "N" :
            print(" Ok ,  as you like \n you are not added")
            break
        else :
            print("wrong chose ")





