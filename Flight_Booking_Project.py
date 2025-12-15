#========================
# Flight Booking Project
#========================
# Scenario
# Flight bookings are created using normal input or string data.
# Tasks
# Create a FlightBooking class with a constructor (passenger_name, seat_no, price)
# Add a class method from_string("Ali,12A,5000")
# Add a class method default_price_booking(passenger_name, seat_no)
# Create 2–3 booking objects for testing
#==================================================================================


class Flight_Booking_Project:

    def __init__(self,passenger_name,seat_no,price):
        self.passenger_name = passenger_name
        self.seat_no = seat_no
        self.price = price
    @classmethod
    def from_string(cls,data):
        passenger_name ,seat_no,price = data.split(",")
        return cls (passenger_name,seat_no,price)
    
    @classmethod
    def default_price_booking(cls,data):
        name,seat_no =data.split(",")
        return cls (name ,seat_no,3000)


    def PassengerDeatils(self):
        print("💫💫💫💫💫💫💫💫💫💫💫💫💫💫💫")    
        print("       Details of Passenger  ")
        print("💫💫💫💫💫💫💫💫💫💫💫💫💫💫💫") 
        print(f"PASSENGER NAME : {self.passenger_name}")
        print(f"SEAT NO : {self.seat_no}")
        print(f"Price : {self.price}")   


p1 = Flight_Booking_Project("Junaid Mustafa",8899,100000)
p1.PassengerDeatils()
p2 = Flight_Booking_Project.from_string("Ali,12A,5000")
p2.PassengerDeatils()
p3 = Flight_Booking_Project.default_price_booking("Manzoor,33B")
p3.PassengerDeatils()



        



