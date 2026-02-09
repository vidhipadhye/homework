# take marks as input from user
print("Enter Marks Obtained in 6 Subjects: ")
math = int(input("maths :"))
biology = int(input("biology :"))
physics = int(input("physics :"))
chemistry = int(input("chemistry :"))

# Let's calculate the percentage of marks
sum = math+biology+physics+chemistry
print("sun of math,biology,physics and chemistry")

perc = (sum/200)*100

print(end="Percentage Mark = ")
print(perc)