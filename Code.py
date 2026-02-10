import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
print('----------------------------------------')
print("       LIBRARY MANAGEMENT SYSTEM")
print('----------------------------------------')
while(True):
    print("Main Menu")
    print("1.Fetch data")
    print("2.Dataframe Statistics")
    print("3.Display Records")
    print("4.Working on Records")
    print("5.Working on Columns")
    print("6.Search specific row/column")
    print("7.Data Visulaization")
    print("8.Exit")
    ch=int(input("Enter your choice:"))
    if ch==1:
        Library=pd.read_csv("E:\\Projects\\Python Project\\project.csv", index_col=0)
    elif ch==2:
        while(True):
            print("library Details")
            print("1. Display the Transpose")
            print("2. Display all column names")
            print("3. Display the indexes")
            print("4. Display the shape")
            print("5. Display the dimension")
            print("6. Display the data types of all columns")
            print("7. Display the size")
            print("8. Exit")
            ch2=int(input("Enter choice:"))
            if ch2==1:
                print(Library.T)
            elif ch2==2:
                print(Library.columns)
            elif ch2==3:
                print(Library.index)
            elif ch2==4:
                print(Library.shape)
            elif ch2==5:
                print(Library.ndim)
            elif ch2==6:
                print(Library.dtypes)
            elif ch2==7:
                print(Library.size)
            elif ch2==8:
                break

    elif ch==3:
        while(True):
            print("Display Records Menu")
            print("1. Top 5 Records")
            print("2. Bottom 5 Records")
            print("3. Specific number of records from the top")
            print("4. Specific number of records from the bottom")
            print("5. Details of a specific department")
            print("6. Exit")
            ch3=int(input("Enter choice"))
            if ch3==1:
               print(Library.head())
            elif ch3==2:
               print(Library.tail())
            elif ch3==3:
               n=int(input("Enter how many records are to be seen from the top:"))
               print(Library.head(n))
            elif ch3==4:
               n=int(input("Enter how many records are to be displayed from the bottom: "))
               print(Library.tail(n))
            elif ch3==5:
               dept=input("Enter the department name for which the details are to be seen:")
               print(Library.loc[dept])
            elif ch3==6:
               break
    elif ch==4:
       while(True):
             print("Working on Records Menu")
             print("1. Insert a specific department Record")
             print("2. Delete a specific department Record")
             print("3. Update a specific department Record")
             print("4. Exit")
             ch4= int(input("Enter choice:"))
             if ch4==1:
                 a= input("Enter deparment name:")
                 b=int(input("Enter the name of new Book:"))
                 c=int(input("Enter the ID of new Book:"))
                 d=int(input("Enter the age of new Book:"))
                 e=int(input("Enter the Number of new Book:"))
                 f=int(input("Enter the Email ID of new Book:"))
                 g=int(input("Enter the Gender of new Book:"))
                 h=int(input("Enter the ward of new Book:"))
                 Library.loc[a]=[b,c,d,e,f,g,h]
                 print("Data successfully updated")
             elif ch4==4:
                  break
    elif ch==5:
       while(True):
             print("Working on Columns Menu")
             print("1. Insert a specific  Column")
             print("2. Delete a specific Column")
             print("3. Exit")
             ch5=int(input("Enter choice:"))
             if ch5==1:
                print("Not allowed")
             elif ch5==2:
                a=input("Enter column name which neeeds to be deleted:")
                Library.drop([a], axis=1, inplace=False)
                print("Column Temporary deleted")
             elif ch5==3:
                  break
    elif ch==6: 
        while(True): 
            print("Search Menu") 
            print("1. Search for the details of a specific book") 
            print("2. Search details of a specific column") 
            print("3. Exit") 
            ch6=int(input("Enter choice")) 
            if ch6==1: 
                st=int(input("Enter the bookid whose details you want to see")) 
                print(Library.loc[st]) 
            elif ch6==2: 
                col=input("Enter column name whose details you want to see") 
                print(Library[col]) 
            elif ch6==3: 
                break

    elif ch==7:                   
       while(True):
             print("Data Visualization Menu")
             print("1.Line Plot")
             print("2.Vertical Bar Plot")
             print("3. Horizontal Bar Plot")
             print("4. Histogram")
             print("5. Exit")
             ch7= int(input("Enter choice:"))
             if ch7==1:
                 n=int(input("How many books from the top you want to plot?"))
                 df= Library.head(n)
                 b=Library["Book_NAME"]
                 n=Library["No. _of_ consumers"]
                 p=Library["Price"]
                 plt.plot(b, n, label="No.of consumers")
                 plt.plot(b, p, label="Price")
                 plt.title("Line Graph representing consumer numbers and price of specific book id")
                 plt.xlabel("Bookid")
                 plt.ylabel("Number")
                 plt.xticks(rotation=30)
                 plt.yticks(rotation=30)
                 plt.legend()
                 plt.grid(True)
                 plt.show()
             elif ch7==2:
                 n=int(input("How many department from the top you want to plot?"))
                 df= Library.head(n)
                 df.plot(kind="bar")
                 plt.title("Bar Graph representing departmentwise numbers")
                 plt.xlabel("DEPARTMENT")
                 plt.ylabel("COUNT of libraryS")
                 plt.show()
             elif ch7==3:
                 n=int(input("How many books from the top you want to plot?"))
                 df= Library.head(n)
                 df.plot(kind="barh")
                 plt.title("Horizontal Bar Graph representing departmentwise numbers")
                 plt.xlabel("DEPARTMENT")
                 plt.ylabel("COUNT of libraryS")
                 plt.show()
             elif ch7==4:
                 n=int(input("How many books from the top you want to plot?"))
                 df=Library.head(n)
                 df.plot(kind="hist")
                 plt.show()
             elif ch7==5:
                 break
    elif ch==8:
       break
