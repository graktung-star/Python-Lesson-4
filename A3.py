print("Enter Marks Obtained in 4 Subjects:  ")
maths = int(input("maths :"))
english = int(input("english :"))
biology_king_of_all  = int(input("biology :"))
chemistry = int(input("chemistry :"))
physics = int(input("physics :"))


sum = maths+english+biology_king_of_all+chemistry+physics
print("sum of maths, english, biology, chemistry and physics", sum)

perc = (sum/500)*100

print(end="Percentage = ")
print(perc)