a=12
b=3
c=4
d=9
answer=b**c+d/b*c+a
print(answer)

n1=int(input("Enter a number for the numerator: "))
n2=int(input("Enter a number for the denomintor: "))
if n1%n2==0:
    print("The numbers is divisible by each other")
else:
    print("The numbers are not divisible by each other")