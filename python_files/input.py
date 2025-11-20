name=input("Enter your name: ")
print("Hello",name)
try:
    num=int(input("Enter a number: "))
    print(num)
    num=num*2
    print(num)
except:
    print("Enter a whole number")

with open("movies.txt") as file:
    for line in file:
        print(line.strip())
with open("heights.txt") as file:
    for line in file:
        print(line.strip())
        info=line.strip().split()
        print(info)
        print(info[0],info[1],"is",info[2],"inches tall.")
