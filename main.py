class Car:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(Car):
    def __init__(self, max_speed, mileage, seating_capacity):
        super().__init__(max_speed, mileage)
        self.seating_capacity = seating_capacity

    def calculate_total_fare(self, fare_per_seat):
        total_fare = self.seating_capacity * fare_per_seat
        return total_fare


my_bus = Bus(120, 15, 50)  
fare = my_bus.calculate_total_fare(100)  
print("Total Bus fare is:", fare)
