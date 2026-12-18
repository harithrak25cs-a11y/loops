num = int(input("Enter a number:"))
original = num
a = 0
while num > 0:
    r = num % 10
    a = a * 10 + r
    num = num // 10

if original == a:
    print("The number is palindrome")
else:
    print("The number is not palindrome")