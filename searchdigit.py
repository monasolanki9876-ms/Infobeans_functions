''' Hospital Record System (Search Digit)
A hospital stores patient IDs as numbers. The administrator wants to verify whether a specific digit exists in a patient ID.
Task
Write a recursive function to determine whether a given digit is present.
Input
Enter Patient ID:
5837264
Enter Digit:
7
Output
Digit Found'''


def search(n,digit):
    if n==0:
      return "Digit not found"
    elif n%10==digit:
       return "Digit found"
    return search(n//10,digit)
n=int(input("Enter patient ID:"))
digit=int(input("Enter digit:"))
print(search(n,digit))
