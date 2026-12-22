# import os
# # create 50 txt file 
# for i in range(1,51) :

#    if i == 25 :
#     myfile = open(f"special-text{i}.txt",'w')
#    else :
#     myfile = open(f"txt{i}.txt",'w')
#     myfile.write(f"Elzero Web School => {i} ")


# print (os.getcwd())
# print (os.path.abspath(__file__))
# # print (os.path.dirname(__file__))

# myfile = open("txt1.txt")   

# myfile.write("Appended => Elzero Web School\n" * 50)
# x = len("Elzero Web School => {i} ")
# b = len("Appended => Elzero Web School")
# print(myfile.tell())
# line_count = 0
# word_count = 0
# char_count = 0
# l_count = 0
# with open("txt1.txt") as f :
#     for line in f :
#         line_count +=1
#         word_count += len(line.split())
#         char_count += len(line)
#         l_count += line.count("l")

# print (f"Number Of Lines Is => {line_count}")
# print (f"Number Of word Is => {word_count}")
# print (f"Number Of char Is => {char_count}")
# print (f"Number Of \"l\" Is => {l_count}")

# import os 

# for i in range (41,51) :
#     os.remove(f"txt{i}.txt")
import pyfiglet

print(pyfiglet.figlet_format("Ahmed Saber"))

