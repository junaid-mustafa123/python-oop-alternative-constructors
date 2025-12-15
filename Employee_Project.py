#=====================
# 3️⃣ Employee Project
#=====================
# Scenario : Employee data is received as a single string.
# Tasks

# Create an Employee class with a constructor (name, salary, department)
# Add a class method from_string("Ali-50000-IT")
# Add a class method default_salary_employee(name, department)
# Create 2–3 employee objects for testing
#==========================================================================

class EmployeeProject:

    company_name = "AMJAD MOTORS SAKRAND" #this is class variable
    def __init__(self,name,salary,dept):
        self.name = name
        self.salary = salary
        self.dept = dept

    @classmethod
    def default_salary_employee(cls,data):
        name , dept = data.split(",")
        return cls (name,dept,0)
    

    @classmethod
    def from_Dict(cls,data):
        return cls (data['Name'],data['Salary'],data['Dept'])
        
            


    def emp_details(self):
        print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
        print("     DETAILS OF EMPLOYEE")
        print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
        print(f"COMAPNY NAME : {self.company_name}")
        print(f"NAME :{self.name}")
        print(f"SALARY :{self.salary}")
        print(f"DEPT :{self.dept}")


    @classmethod
    def from_String(cls,data):
        name ,salary,dept = data.split(",")
        return cls(name,salary,dept)
emp1 = EmployeeProject("KASHIF",19000,'HR')
emp1.emp_details()
emp2 = EmployeeProject.from_String("JUNAID,8000,LAB INCHARGE")
emp2.emp_details()
emp3 = EmployeeProject.default_salary_employee("ALI , CHAIRMAIN")
emp3.emp_details()
        # print("⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
emp4 = EmployeeProject.from_Dict({"Name":"Amjad","Dept":"Sales man","Salary":9000})
emp4.emp_details()        















         