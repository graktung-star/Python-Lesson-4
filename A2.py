Amount = int(input("Please enter amount for withdraw"))

note_1 = Amount//100
note_2 = (Amount%100)//20
note_3 = ((Amount%100)%20)//10


print ("notes of 100 pounds" , note_1)
print ("notes of 20 pounds" , note_2)
print ("notes of 10 pounds" , note_3)