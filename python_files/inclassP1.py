print("Exercise 1")
for i in range(0,21,3):
    print(i)


print("Exercise 2")
counter = 0
sum = 0
while counter <= 50:
    sum = counter + sum
    counter +=2
print(sum)

print("Exercise 3")
numbers = [5, 8, 2, 15, 10, 3, 7]
for i in range (len(numbers)):
    if numbers[i] > 5:
        print(numbers[i])

print("Challenge")

numbers2 = [1,2,3,4,5]
running_Sum =[]
running_Sum.append(numbers2[0])

for i in range (1,len(numbers2)):
    running_Sum.append(running_Sum[i-1] + numbers2[i])
print(running_Sum)


def hello_world ():
    print("Hello World!")

hello_world()

def hello(name):
    print("hello",name)

hello("king")


def swap(lst):
    first = lst[len(lst) -1]
    last = lst[0]
    lst[0] = first
    lst[len(lst)-1] = last
    print(lst)

swap([0,3,8,4,5])
swap([9,7,9,2,3,4,5])
swap([1,2,3,4,5])

full_name = "Antonio Cascio"

first = full_name[0]
last = full_name[-1]

first_name = full_name[:7]
last_name = full_name[8:]
print(first_name)
print(last_name)