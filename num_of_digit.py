#Write a Python program to count the number of digits in an integer.
#took online help 
num = int(input("Enter an integer: "))

# Handle the edge case for 0
if num == 0:
    digit_count = 1
else:
    digit_count = 0
    temp = abs(num)
    
    # Loop to strip away the last digit one by one
    while temp > 0:
        digit_count += 1
        temp = temp // 10  # Removes the last digit

print(f"The number of digits is: {digit_count}")
