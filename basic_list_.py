#create a list of 5 numbers.print the first element,last elements,and lengthof the list.
numbers = [10, 20, 30, 40, 50]

print("First element:", numbers[0])
print("Last element:", numbers[-1])
print("Length of the list:", len(numbers))
#Take a list of numbers and find the sum and average using built in functions.
numbers = [1, 2, 3, 4, 5]

print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
#cretae a list of fruits.Add a new fruit using .append()and insert one at position 2 using .insert.
fruits = ["apple", "banana", "mango"]

# Add a new fruit at the end
fruits.append("orange")

# Insert a fruit at position 2
fruits.insert(2, "grapes")

print(fruits)
#Remove an element from a list using .remove() and delete the list element using.pop().
numbers = [10, 20, 30, 40, 50]
numbers.remove(30)
numbers.pop()
print(numbers)
#Create a list with duplicate numbers. Use count() to check how many times a number appears.
numbers = [1, 2, 2, 3, 2, 4]
print(numbers.count(2))
#write a program to check if a number exits in a list or not.
numbers = [10, 20, 30, 40, 50]
num = int(input("Enter a number: "))

if num in numbers:
    print("Number exists in the list")
else:
    print("Number does not exist in the list")
#create a list of 5 integers.Use .index() to find the position of a given number. 
numbers = [1, 2, 3, 4, 5]
print(numbers.index(3))
#Sort a list in ascending and descending order using.sort() and reverse=True.
numbers = [4, 1, 5, 2, 3]

# Ascending order
numbers.sort()
print("Ascending:", numbers)

# Descending order
numbers.sort(reverse=True)
print("Descending:", numbers)
#Reverse a list using .reverse() method.
numbers = [1, 2, 3, 4, 5]
numbers.reverse()
print(num
