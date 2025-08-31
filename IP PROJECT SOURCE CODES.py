import pandas as pd
import matplotlib.pyplot as plt

D1={"PRODUCT_ID":["T105","D221","D436","D704","T639"],"TYPE":["Collared Shirt","Maxi dress","Midi dress","Halter dress","Crew neck T-Shirt"], "MATERIAL":["Cotton","Chiffon","Silk","Satin","Polyester"], "BRAND":["US Polo","YSL","Chanel","Celine Dior",”Addidas],"COLOR":["Blue","Black","White","Green","Beige"],"SIZE":["M","XS","S","L","S"],"PRICE":[1020,800,760,2860,3180]}

print("---------------------------Welcome To Boutique Management System------------------------------")

def addNewProduct():
    PRODUCT_ID = input("Enter the ID:")
    TYPE = input("Enter the type:") 
    MATERIAL = input("Enter the material:")
    BRAND = input("Enter the brand:")
    COLOR = input("Enter the color:")
    SIZE = input("Enter the size:")
    PRICE = int(input("Enter the price:"))

    df =pd.read_csv("productrecords.csv")
    n = df["PRODUCT_ID"].count()
    df.at[n] =[PRODUCT_ID,TYPE,MATERIAL,BRAND,COLOR,SIZE,PRICE]
    df.to_csv("productrecords.csv",index = False)
    print("Product added successfully")

def searchProduct():
    PRODUCT_ID = int(input("Enter the product ID:"))
    df = pd.read_csv("productrecords.csv")
    df = df.loc[df["PRODUCT_ID"] == PRODUCT_ID]
    if df.empty:
        print("Product not found!")
    else:
        print("Product details are:")
        print(df)

def deleteProduct():
    PRODUCT_ID = int(input("Enter the product ID:"))
    df = pd.read_csv(r"productrecords.csv")
    df = bdf.drop(df[df["PRODUCT_ID"] == PRODUCT_ID].index)
    df.to_csv("productrecords.csv")
    print("Record deleted successfully")
    print(df)

def showProduct():
    df = pd.read_csv("PRODUCT_ID.csv",index_col= False)
    print(df)

def addNewCustomer():
    CUST_ID = float(input("Enter a customer ID:"))
    CUST_NAME = input("Enter customer name:")
    PHONE_NO = int(input("Enter a customer phone number:"))
    cdf = pd.read_csv("customertable.csv")
    n = cdf["CUST_ID"].count()
    cdf.at[n] = [CUST_ID,CUST_NAME,PHONE_NO]
    cdf.to_csv("customertable.csv",index = False)
    print("New customer added successfully")
    print(cdf)

def searchCustomer():
     CUST_NAME = input("Enter Customer name:")
     cdf = pd.read_csv("customertable.csv")
     cdf = cdf.loc[bdf["CUST_NAME"] == CUST_NAME]
     if cdf.empty:
         print("No customer found with given name")
     else:
         print("Customer details are:")
         print(cdf)

def deleteCustomer():
    CUSTID = float(input("Enter a customer id:"))
    cdf = pd.read_csv("customertable.csv")
    cdf = df.drop(df[df["CUST_ID"] == CUST_ID].index)
    cdf.to_csv("customertable.csv")
    print("Customer deleted successfully")
    print(cdf)

def showCustomers():
    cdf = pd.read_csv("customertable.csv",index_col= False)
    print(cdf)

def showCharts():
    print("The sales of the product is:")
    df = pd.read_csv("productrecords.csv")
    df = df[["PRODUCT_ID","PRICE"]]
    plt.bar(df["PRODUCT_ID"],df["PRICE"])
    plt.xlabel("PRODUCT_ID------->")
    plt.ylabel("PRICE--------->")
    plt.show()


def showMenu():
    print("---------------------------------------------------------------------------------------")
    print("                                 BOUTIQUE MANAGEMENT SYSTEM                                   ")
    print("---------------------------------------------------------------------------------------")
    print("Press 1 - Add A New Product")
    print("Press 2 - Search For A Product")
    print("Press 3 - Delete A Product")
    print("Press 4 - Show All Products")
    print("Press 5 - Add A New Customer")
    print("Press 6 - Search For A Customer")
    print("Press 7 - Delete A Customer")
    print("Press 8 - Show All Customers")
    print("Press 9 - To View Charts")
    print("Press 10 - To Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
            addNewProduct()
    elif choice == 2:
            searchProduct()
    elif choice == 3:
            deleteProduct()
    elif choice == 4:
            showProduct()
    elif choice == 5:
            addNewCustomer()
    elif choice == 6:
            searchCustomer()
    elif choice == 7:
           deleteCustomer()
    elif choice == 8:
            showCustomers()
    elif choice == 9:
            showCharts()
    elif choice == 10:
            print()
    else:
            print("Invalid Option Selected")
    print("THANKYOU FOR VISITING OUR STORE")
