
scores_list = {  'Math': 90, 'Science' : 80, 'Language' : 70}

def get_the_scores(name ="" , **scores ):
    print("*"*40)
    if name != "" :
        print (f"Hello {name} ")

    if scores :
        print('This Is Your Score Table')
        for sub , score in scores.items():
            print(f"{sub} == > {score}")


    else :
        print("you Have No Scores To Show")
        




    
              # Test 1
# Test 1
get_the_scores("Osama", **scores_list)

# # Output
# "Hello Osama This Is Your Score Table:"
# "Math => 90"
# "Science => 80"
# "Language => 70"

# Test 2
get_the_scores("Osama")

# # Output
# "Hello Osama You Have No Scores To Show"

# Test 3
get_the_scores(**scores_list)

# # Output
# "Math => 90"
# "Science => 80"
# "Language => 70"