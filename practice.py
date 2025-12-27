from utils import greet
greet("Ruth")

a = 10
b =3
print(a % b)

count = 1

while count <= 5:
    print(count)
    count += 1
print("Finished counting!")

for i in range(5):
    print(i)
print("Loop is done!")

fruits = ["apple", "banana", "mango"]

print(fruits[0])   # apple
fruits.append("orange")

for fruit in fruits:
    print(fruit)
print("All fruits are listed.")

def greet(name):
    print("Hello", name)

greet("Ruth")

def add(a, b):
    return a + b

result = add(3, 5)
print(result)

student = {
    "name": "Ruth",
    "age": 22,
    "course": "Python"
}

print(student["name"])
print(student["age"])

def add_numbers(a, b):
    result = a + b
    return result

sum1 = add_numbers(5, 10)
print(sum1)

sum2 = add_numbers(20, 30)
print(sum2)


