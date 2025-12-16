num = int(input("Enter a number: "))
product = 1
for i in range(1,num+1):
    product *= i
factorial = product
print("factorial of {number} is :{factorial}".format(number=num, factorial=factorial))