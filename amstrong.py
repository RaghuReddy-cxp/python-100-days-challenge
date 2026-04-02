#Amstrong checker
# the count of a number is power for each number and the sum will be equal to  that actual number
num = int(input("Enter a number:"))
#take a temporary variable to store the num
temp = num
count = len(str(num))
sum = 0

while  temp  > 0:
    digit = temp % 10
    sum += digit ** count
    temp //= 10

if  sum == num:
    print(f"{num} is a amstrong number")
else:
    print(f"{num} is not a amstrong number")
