#================================
# 4️⃣ Product Inventory Project
#================================
# Scenario :Product information comes in text format.
# Tasks
# Create a Product class with a constructor (name, price, quantity`)
# Add a class method from_string("Laptop:50000:5")
# Add a class method default_quantity_product(name, price)
# Create 3–4 product objects for testing
#======================================================================


class Product_Inventory_Project:
    def __init__(self,name,price,qty):
        self.name=name
        self.price = price
        self.qty=qty

    @classmethod
    def from_string(cls,data):
        name,price,qty = data.split(":")  
        return cls (name,price,qty) 


    @classmethod
    def default_qty_product(cls,data):
        name , price = data.split(",")
        return cls (name,price ,1)


    def product_Details(self):
        print("================================")  
        print("     DETAILS OF THE PRODUCT      ") 
        print("================================")  
        print(f"NAME : {self.name}")
        print(f"Price : {self.price}")
        print(f"Quantity : {self.qty}")


p1 = Product_Inventory_Project("lays",20,200)
p1.product_Details()
p2 = Product_Inventory_Project.from_string("Laptop:50000:5")
p2.product_Details()
p3 = Product_Inventory_Project.default_qty_product("Mehran car,1.5M")
p3.product_Details()


        


