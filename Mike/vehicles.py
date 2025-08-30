# Base class: Vehicle
class Vehicle:
    def move(self):
        return "Moving in some way..."


# Subclass: Car
class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road!"


# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky!"


# Subclass: Boat
class Boat(Vehicle):
    def move(self):
        return "🚢 Sailing on the water!"


# Subclass: Bike
class Bike(Vehicle):
    def move(self):
        return "🚴 Pedaling on the street!"


# ---- Example Usage ----
vehicles = [Car(), Plane(), Boat(), Bike()]

for v in vehicles:
    print(v.move())
