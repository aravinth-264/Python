#first find order and divisor for the number
#to find order and divisor use log
#order = int(log(input)) and divisor = 10^order
#first digit = input/divisor and last digit = input%10
#if first digit == last ligit remove them 
#divisor = divisor/100

import math
def is_palindrome(n):
    if n < 0:
        return False
    if n < 10:
        return True
    divisor = 10 ** int(math.log10(n))
    while n > 0:
        if (n // divisor) != (n % 10):
            return False
        n = (n % divisor) // 10
        divisor //= 100
    return True
num=int(input("Enter your number:"))
if is_palindrome(num):
    print("Palindrome")
else:
    print("Not a Palindrome")