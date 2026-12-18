num = int(input("enters number"))
product = 1
while(num>0):
    r=num%10
    product=product*r
    num=num//10
print("The product of digits in the number is:",product)