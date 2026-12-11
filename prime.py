''' Mobile Recharge System
A telecom company issues lucky recharge coupons only if the coupon number is prime.
Task
Write a recursive function to determine whether a given number is prime.
Input
Enter Coupon Number:
29
Output
Prime Number'''

def prime(n,i):
    if n<=1:
       return "Not prime no."
    elif i==n:
        return "Prime no."
    elif n%i==0:
        return "Not prime no."
    return prime(n,i+1)

n=int(input("Enter Coupan number:"))
print(prime(n,2))