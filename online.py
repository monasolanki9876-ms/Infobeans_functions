'''3. Online Shopping Discount (Using filter() and map() with Lambda Expressions)
An online shopping website is running a Festive Sale. Customers who purchase products worth ₹2,000 or more are eligible for a 20% discount.
As a software developer, your task is to:
Filter the prices of products that are ₹2,000 or more.
Calculate the discounted price by applying a 20% discount.
Display the final discounted prices.
Note: Use filter() to identify eligible products and map() to calculate the discounted prices. Both operations must use lambda expressions.
Input Format
The first line contains an integer N, representing the number of products.
The second line contains N space-separated product prices.
Output Format
Display the discounted prices of all eligible products.
Sample Input
Enter the number of products:
6
Enter the product prices:
1500 2500 1800 3000 4500 1200
Sample Output
Discounted Prices:
2000.0 2400.0 3600.0'''

n=int(input("Enter number of products:"))
print("Enter the product prices:")
l=[]
for i in range(n):
    l.append(int(input()))
print(l)
eligible=list(filter(lambda x:x>=2000,l))
result=list(map(lambda x:x-(x*20/100),eligible)) 
print(result)   