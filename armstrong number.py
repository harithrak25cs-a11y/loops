num = int(input("Enter a number: "))
sum = num
total = 0
while num > 0:
    r = num % 10
    total = total + (r ** 3)
    num = num // 10
if sum == total:
    print("The number is an Armstrong number")
else:
    print("The number is not an Armstrong number")
