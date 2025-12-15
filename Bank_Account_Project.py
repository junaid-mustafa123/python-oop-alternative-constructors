# 2️⃣ Bank Account Project

# Scenario: Bank mein account create karna hai.

# Task:

# BankAccount class with normal constructor (name, balance)

# Class method zero_balance_account(name) → balance 0 set kare

# Class method from_string(data) → "Ali,5000" string se object create kare

# Extra: 3 accounts create karo, ek normal, ek zero_balance, ek from_string        


class BankAccountProject:

    def __init__(self,name,balance):
        self.name=name
        self.balance=balance


    @classmethod
    def zero_balance_account(cls,name):
        return cls (name,0)
   
    @classmethod
    def from_string(cls,data):
        name,balance = data.split(",")
        return cls(name,int(balance))
    
    @classmethod
    def from_dict(cls,data):
        return cls(data['Name'],data['Balance'])


ac1 = BankAccountProject('JUNAID MUSTAFA',7000) 
print("*********************")
print("1️⃣ .ACC HOLDER DETAILS ") 
print("*********************")
print(f"NAME : {ac1.name}")
print(f"BALANCE : {ac1.balance}")

ac2 = BankAccountProject.zero_balance_account("KASHIF")
print("*********************")
print("2️⃣ .ACC HOLDER DETAILS ") 
print("*********************")
print(f"NAME : {ac2.name}")
print(f"BALANCE : {ac2.balance}")

ac3 = BankAccountProject.from_string("AMJAD,8000")
print("*********************")
print("3️⃣ .ACC HOLDER DETAILS ") 
print("*********************")
print(f"NAME : {ac3.name}")
print(f"BALANCE : {ac3.balance}")


ac4 = BankAccountProject.from_dict({"Name":"PARYAL","Balance":80000})
print("*********************")
print("4️⃣ .ACC HOLDER DETAILS ") 
print("*********************")
print(f"NAME : {ac4.name}")
print(f"BALANCE : {ac4.balance}")
print("***********************")



# 3️⃣ Employee Project

# Scenario: Company ka data aa raha hai "Name-Salary-Department"

# Task:

# Employee class normal constructor (name, salary, dept)

# Class method from_string → string se object create kare

# Class method default_salary_employee(name, dept) → salary automatically 0

# Extra: 2–3 employees create karo using different constructors