


def get_score(**scores) :

    for sub , score in scores.items():
        print(f"{sub} => {score}") 





# # Tests
get_score(Math=90, Science=80, Language=70)

# # Output
# "Math => 90"
# "Science => 80"
# "Language => 70"