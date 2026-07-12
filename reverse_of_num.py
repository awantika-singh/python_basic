#Write a Python program to count the number of digits in an integer.
#took online help 
num = int(input("Enter an integer: "))

# Handle the edge case for 0
if num == 0:
    print("The no. is zero")
else:
    digit_count = 0
    temp = abs(num)
    
    while temp > 0:
        digit_count += 1
        rem = temp % 10  # Removes the last digit
        rem = 
print(f"The number of digits is: {digit_count}")
