'''3.ONLINE SHOPPING SYSTEM
Scenario:
An e-commerce company wants to develop an Online Shopping System.
 The application should be menu-driven and should demonstrate different types of arguments used in Python functions.
MENU
1. Customer Registration
2. Product Information
3. Generate Invoice
4. Add Multiple Products
5. Display Customer Profile
6. Exit
Requirements
Choice 1 – Customer Registration
* Accept Customer Name, Email, and Mobile Number.
* Pass the values to a function using Positional Arguments.
* Display the registered customer details.
Choice 2 – Product Information
* Accept Product Name, Price, and Category.
* Call the function using Keyword Arguments.
* Display the product details.
Choice 3 – Generate Invoice
* Accept Product Name and Price.
* Tax Percentage should have a default value.
* Use Default Arguments while generating the invoice.
* Display the final amount.
Choice 4 – Add Multiple Products
* Allow the user to enter any number of product prices.
* Pass all prices to a function using Variable Length Arguments (*args).
* Calculate and display the total bill amount.
Choice 5 – Display Customer Profile
* Accept any number of customer details such as Name, City, Email, Mobile, Membership Type, etc.
* Pass the details using Arbitrary Keyword Arguments (**kwargs).
* Display all customer information.
Choice 6 – Exit
Sample Execution
Enter Choice : 1
Enter Name : Ajay
Enter Email : [ajay@gmail.com](mailto:ajay@gmail.com)
Enter Mobile : 9876543210
Customer Registered Successfully
---
Enter Choice : 2
Enter Product Name : Laptop
Enter Price : 55000
Enter Category : Electronics
Product Details Displayed Successfully
---
Enter Choice : 3
Enter Product Name : Laptop
Enter Price : 55000
Invoice Generated Successfully
---
Enter Choice : 4
Enter Number of Products : 4
Enter Price 1 : 100
Enter Price 2 : 200
Enter Price 3 : 300
Enter Price 4 : 400
Total Bill Amount : 1000
---
Enter Choice : 5
Customer Profile Displayed Successfully
---
Enter Choice : 6
Thank You. Program Terminated.
Important Instructions
1. Choice 1 must use Positional Arguments.
2. Choice 2 must use Keyword Arguments.
3. Choice 3 must use Default Arguments.
4. Choice 4 must use Variable Length Arguments (*args).
5. Choice 5 must use Arbitrary Keyword Arguments (**kwargs).
6. Use separate functions for each menu option.
7. Implement the solution using a menu-driven approach.
8. Maintain proper code readability and formatting.'''

def cus_registration():
                name=input("Enter name:")
                email=input("Enter email:")
                mob=int(input("Enter mobile no.:"))
                print("Registration Successfull !!")
                return name,email,mob
def product_info():
                pname=input("Enter Product name:")
                price=int(input("Enter Price:"))
                cat=input("Enter Category:")
                print("Product Details Displayed Successfully")
                return pname,price,cat
def gen_invoice():
                pname=input("Enter product name:")
                price=int(input("Enter Price:"))
                print("Invoice Generated Successfully")
                return pname,price
def add_products():
                n=int(input("Enter number of Products:"))
                products=[]
                total=0
                for i in range(1,n+1):
                    p=int(input("Enter price"+str(i)+":"))
                    products.append(p)
                    total+=p
                print("Total Bill Amount:",total)
                return n,total
def display(name,email,mob,pname,price,cat,n,total):
                print("====== Profile Display ======")
                print("Name:",name)
                print("Email:",email)
                print("Mobile no.:",mob)
                print("Product name:",pname)
                print("Price:",price)
                print("Category:",cat)
                print("No. of Product:",n)
                print("Total Bill:",total)
                print("Customer Profile Displayed Successfully")
                return 
while True:
    print("1. Customer Registration")
    print("2.Product Information")
    print("3.  Generate Invoice")
    print("4. Add Multiple Products")
    print("5. Display Customer Profile")
    print("6. Exit")

    choice=int(input("Enter your choice:"))

    match choice:
        case 1:
            name,email,mob=cus_registration()
        case 2:
            pname,price,cat=product_info()
        case 3:
            pname,price =gen_invoice()
        case 4:
            n,total=add_products()   
        case 5:
            result=display(name,email,mob,pname,price,cat,n,total)
            
        case 6:
            print("Thank You. Program Terminated.")
            break    





'''
while True:
    print("1. Customer Registration")
    print("2.Product Information")
    print("3.  Generate Invoice")
    print("4. Add Multiple Products")
    print("5. Display Customer Profile")
    print("6. Exit")

    choice=int(input("Enter your choice:"))

    match choice:
        case 1:
            def cus_registration():
                name=input("Enter name:")
                email=input("Enter email:")
                mob=int(input("Enter mobile no.:"))
                print("Registration Successfull !!")
                return name,email,mob
            name,email,mob=cus_registration()
        case 2:
            def product_info():
                pname=input("Enter Product name:")
                price=int(input("Enter Price:"))
                cat=input("Enter Category:")
                print("Product Details Displayed Successfully")
                return pname,price,cat
            pname,price,cat=product_info()
        case 3:
            def gen_invoice():
                pname=input("Enter product name:")
                price=int(input("Enter Price:"))
                print("Invoice Generated Successfully")
                return pname,price
            pname,price =gen_invoice()
        case 4:
            def add_products():
                n=int(input("Enter number of Products:"))
                for i in range(n):
                    p=int(input("Enter price",i+1))
                    return p
            p=add_products()    
        case 5:
            def display(cus_registration,product_info):
                return 
        case 6:
            print("EXIT")
            break    





'''