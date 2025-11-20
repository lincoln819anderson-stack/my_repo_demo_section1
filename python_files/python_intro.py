print("Hello world!")

#single line comment

'''
one line
two lines
three lines
'''

# x=100
# y=11
# z=10
#highlight then control + forwardslash

x=100
y=10.1
x=x+y
print(x)
x="hello"
print(x)

#math operators
x=100
y=3
z=int(x/y)
print(z)
z=x//y
print(z)

min_val=min(10,1)
print(min_val)
raised=pow(2,4)
print(raised)
raised=2**4
print(raised)

#conditional statements
if x<0:
    print("negative")
else:
    print("positive")

if x<0 and y<0:
    print("negative")
if x<0:
    print("negative")
elif y<0:
    print("negative")
else:
    print("positive")

counter=0
while counter<10:
    print(counter)
    counter+=1

print()

a_list=[1,2,3,4,5]

for i in range(5):
    print(i,a_list[i])

print()

for i in range(len(a_list)):
    print(i,a_list[i])

print()

for i in range(len(a_list)-1,-1,-1):
    print(i,a_list[i])

print()

for i in range(2,11,2):
    print(i)

print()

for i,val in enumerate(a_list):
    print (i,val)

print()

for value in a_list:
    print(value, end =" ")

print()
print()

#Excersise 1
print("Excersise 1:")
for i in range(2,20,3):
    print(1+i)

print()

#Excersise 2
print("Excersise 2:")
counter=0
total=0
while counter<51:
    total+=counter
    counter+=2
print(total)
print()

#Excerise 3
print("Excerise 3:")
numbers = [5, 8, 2, 15, 10, 3, 7]
for val in numbers:
    if val>5:
        print(val)


def hello_world():
    print("Hello World!")

hello_world()

def hello(name="Kevin"):
    print("Hello", name)
hello("Jake")

def swap(list):
    first=list[len(list)-1]
    list[len(list)-1]=list[0]
    list[0]=first
    print(list)
swap([1,2,3])

full_name="Lincoln Anderson"
first=full_name[0]
last=full_name[-1]
first_name=full_name[:7]
last_name=full_name[8:len(full_name)]
print(first_name)
print(last_name)

