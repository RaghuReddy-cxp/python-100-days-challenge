#filebased  calculator
op1 =  input("Enter first number:")
op2 = input("Enter second number:")
operator = input("Enter operator:")
#creating a file
with open("input.txt", "w") as f:
    f.write(f"{op1} {op2} {operator}")

#open input file in read mode
with open("input.txt" ,"r") as f:
    data = f.read().split()


#extract values
num1 = float(data[0])
num2 = float(data[1])
operator = data[2]

#perform operations
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Division by Zero"
else:
    result = "invalid operator"

#write result to output file
with open("output.txt", "w") as f:
    f.write(f"Result = {result}")

print("Calculation completed. check output.txt")