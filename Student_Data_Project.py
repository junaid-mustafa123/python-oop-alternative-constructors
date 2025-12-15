#===========================
# 1️⃣ Student Data Project
#===========================
# Scenario
# Student data comes as a string or a dictionary.
# Tasks
# Create a Student class with a constructor (name, age, grade)
# Add a class method from_string("Ali,20,A")
# Add a class method from_dict({"name":"Ali","age":20,"grade":"A"})
# Create 3–4 student objects for testing
#===================================================================




class StudentDataProject:
    def __init__(self,name,age,grade):
        self.name=name #intance varible 
        self.age=age
        self.grade=grade

    @classmethod
    def from_string(cls,data2):
        name,age,grade=data2.split(",")
        return cls(name,int(age),grade)    
    
    @classmethod
    def from_dict(cls,data1):
        return cls(data1['name'],data1['age'],data1['grade'])


s1 = StudentDataProject('junaid',19,'b')
s2 = StudentDataProject.from_string("kashif,10,D")
s3 = StudentDataProject.from_dict({"name":"Ali", "age":20, "grade":"A"})

print("=======================")
print("DETAIL OF STUDENT 1 : ")   
print("=======================")
print(f"Name : {s1.name}")
print(f"AGE : {s1.age}")
print(f"GRADE : {s1.grade}")
print("=======================")
print("DETAIL OF STUDENT 2 : ")  
print("=======================")
print(f"Name : {s2.name}")
print(f"AGE : {s2.age}")
print(f"GRADE : {s2.grade}")
print("=======================")
print("DETAIL OF STUDENT 3 : ")  
print("=======================")
print(f"Name : {s3.name}")
print(f"AGE : {s3.age}")
print(f"GRADE : {s3.grade}")


        
