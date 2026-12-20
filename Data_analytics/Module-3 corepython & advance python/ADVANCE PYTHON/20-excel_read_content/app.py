
import pandas as pd
import openpyxl

while True:
    print("===============================")
    print("=====employee salary management system=====")
    print("=======6========================")
    print("press 1 total count of employee")
    print("press 2 total salary of employee")
    print("press 3 average salary of employee")
    print("press 4 minimum salary of employee")
    print("press 5 maximum salary of employee")
    print("press 6 department wise total salary of employee")
    print("press 7 exit") 

    choice = int(input("enter your choice: "))
    df=pd.read_excel("employee.xlsx", engine="openpyxl")    
    print(df)   

    if choice == 1:
        print("total count of employee is:", df['id'].count())
    elif choice == 2:
        print("total salary of employee is:", df['salary'].sum())
    elif choice == 3:
        print("average salary of employee is:", df['salary'].mean())
    elif choice == 4:
        print("minimum salary of employee is:", df['salary'].min())
    elif choice == 5:
        print("maximum salary of employee is:", df['salary'].max())
    elif choice == 6:
        dept_salary = df.groupby('department')['salary'].sum()
        print(dept_salary)
        
        
        
        