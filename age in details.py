
age = int (input("enter your age :").strip())
months = age * 12 
weeks = months * 4 
days = age *365 
hours = days * 24 
minutes = hours * 60 
seconds = minutes * 60 

if 10 < age < 100 :
    print("*" * 40 )
    print (f"Your Age In Months Is {months:,} Months")
    print (f"Your Age In weeks Is {weeks:,} weeks")
    print (f"Your Age In days Is {days:,} days")
    print (f"Your Age In hours Is {hours:,} hours")
    print (f"Your Age In minutes Is {minutes:,} minutes")
    print (f"Your Age In seconds Is {seconds:,} seconds")
    print("*" * 40 )

else :
    print("out of range :( ")
