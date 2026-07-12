#Write a Python program to create a list of five integers and display all elements.
# Write a Python program to find the largest element in a list.
#Write a Python program to find the smallest element in a list.
#Write a Python program to calculate the sum of all elements in a list.
x = int(input("Enter first no."))
y = int(input("Enter second no."))
z = int(input("Enter third no."))
a = int(input("Enter forth no."))
b = int(input("Enter fifth no."))

num = [x,y,z,a,b]
print(num)
print(f"Largest no. is {max(num)}")
print(f"Smallest no. is {min(num)}")
print(f"Sum of numbers is {sum(num)}")