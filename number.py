'''2.NUMBER ANALYSIS SYSTEM
Scenario:
A software company wants to develop a Number Analysis System. The application should be menu-driven and perform different mathematical operations on a given number.
MENU
1. Check Perfect Number
2. Check Prime Number
3. Find Reverse of a Number
4. Calculate Factorial
5. Display Factors of a Number
6. Exit
Requirements
Choice 1 – Check Perfect Number
* Accept a number from the user.
* Pass the number to a function.
* The function should return True if the number is Perfect, otherwise False.
* Display an appropriate message based on the returned value.
Choice 2 – Check Prime Number
* Accept a number from the user.
* Pass the number to a function.
* The function should return a message such as "Prime Number" or "Not a Prime Number".
* Display the returned message.
Choice 3 – Find Reverse of a Number
* Accept a number from the user.
* Pass the number to a function.
* The function should return the reversed number.
* Display the returned value.
Choice 4 – Calculate Factorial
* Accept a number from the user.
* Pass the number to a function.
* The function should return the factorial value.
* Display the returned value.
Choice 5 – Display Factors of a Number
* Accept a number from the user.
* Pass the number to a function.
* The function should return all factors of the given number.
* Display the returned factors.
Choice 6 – Exit
Sample Output
Enter Choice : 1
Enter Number : 28
28 is a Perfect Number
---
Enter Choice : 2
Enter Number : 17
Prime Number
---
Enter Choice : 3
Enter Number : 1234
Reverse Number : 4321
---
Enter Choice : 4
Enter Number : 5
Factorial : 120
---
Enter Choice : 5
Enter Number : 12
Factors : 1 2 3 4 6 12
---
Important Instructions
1. Create separate functions for each operation.
2. Use parameters to pass values to functions.
3. Use return statements appropriately.
4. Different functions should return different types of values such as Boolean, String, Integer, and Collection/List.
5. Avoid using global variables.
6. Implement the solution using a menu-driven approach.
7. Write meaningful function names and maintain proper code readability'''

def perfect_no(n) :
                sum=0
                for i in range(1,n):
                    if n%i==0:
                        sum+=i
                if sum==n:
                    return True
                else:
                    return False
def check_prime(n) :
                if n<2:
                    return "Not a prime no."
                for i in range(2,n):
                    if n%i==0:
                        return "Not a prime no."
                return "Prime no."           
def reverse_no(n):
                rev=0
                while n>0:
                    rev=rev*10+n%10
                    n=n//10
                return rev
def cal_fact(n):
                fact=1
                for i in range(1,n+1):
                    fact=fact*i
                return fact
def display_fact(n):
                factors=[]
                for i in range(1,n):
                    if n%i==0:
                        factors.append(i)
                return factors   



while True:
    print("1. Check Perfect Number")
    print("2. Check Prime Number")
    print("3. Find Reverse of a Number")
    print("4. Calculate Factorial")
    print("5. Display Factors of a Number")
    print("6. Exit")

    choice=int(input("Enter choice:"))
    match choice:
        case 1:
            n=int(input("Enter number:"))
            perfect=perfect_no(n)
            if perfect:
                print(n,"is a perfect no.")
            else:
                print(n,"is not a perfect no.")   
        case 2:       
            n=int(input("Enter number:"))
            prime=check_prime(n)
            print(prime)       
        case 3:
            n=int(input("Enter number:"))
            reverse=reverse_no(n)
            print(reverse)    
        case 4:
            n=int(input("Enter number:"))
            fact=cal_fact(n)
            print(fact)    
        case 5:
            n=int(input("Enter number:"))
            factors=display_fact(n)
            print(factors)     
        case 6:
            print("EXIT")
            break    



'''
while True:
    print("1. Check Perfect Number")
    print("2. Check Prime Number")
    print("3. Find Reverse of a Number")
    print("4. Calculate Factorial")
    print("5. Display Factors of a Number")
    print("6. Exit")

    choice=int(input("Enter choice:"))
    match choice:
        case 1:
            def perfect_no(n) :
                sum=0
                for i in range(1,n):
                    if n%i==0:
                        sum+=i
                if sum==n:
                    return True
                else:
                    return False
            n=int(input("Enter number:"))
            perfect=perfect_no(n)
            if perfect:
                print(n,"is a perfect no.")
            else:
                print(n,"is not a perfect no.")   
        case 2:
            def check_prime(n) :
                if n<2:
                    return "Not a prime no."
                for i in range(2,n):
                    if n%i==0:
                        return "Not a prime no."
                return "Prime no."           
            n=int(input("Enter number:"))
            prime=check_prime(n)
            print(prime)       
        case 3:
            def reverse_no(n):
                rev=0
                while n>0:
                    rev=rev*10+n%10
                    n=n//10
                return rev
            n=int(input("Enter number:"))
            reverse=reverse_no(n)
            print(reverse)    
        case 4:
            def cal_fact(n):
                fact=1
                for i in range(1,n+1):
                    fact=fact*i
                return fact
            n=int(input("Enter number:"))
            fact=cal_fact(n)
            print(fact)    
        case 5:
            def display_fact(n):
                factors=[]
                for i in range(1,n):
                    if n%i==0:
                        factors.append(i)
                return factors   
            n=int(input("Enter number:"))
            factors=display_fact(n)
            print(factors)     
        case 6:
            print("EXIT")
            break    
'''

                              


                           