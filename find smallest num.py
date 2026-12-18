num =int(input("enter a number"))
smallest =9 
while num>0:
    r=num%10
    if r<smallest:
        smallest=r
    num=num//10
print("The smallest digit is:", smallest)