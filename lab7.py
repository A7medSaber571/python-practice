# Input
my_ranks = {
  'Math': 'A',
  "Science": 'B',
  'Drawing': 'A',
  'Sports': 'C'
}

points = {
  'A' : 100 ,
  'B' : 80  ,
  'C' : 40 
}

sum= 0

for subject in my_ranks :

    print(f"My Rank in {subject} Is {my_ranks[subject]} And This Equal {points[my_ranks[subject]]} Points")
    sum += points[my_ranks[subject]]

print (f"Total Points Is {sum}")
# # Needed Output
# "My Rank in Math Is A And This Equal 100 Points"
# "My Rank in Science Is B And This Equal 80 Points"
# "My Rank in Drawing Is A And This Equal 100 Points"
# "My Rank in Sports Is C And This Equal 40 Points"
# "Total Points Is 320"