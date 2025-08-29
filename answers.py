
# Task1: Design Your Own Class! 
# Example: Smartphone Class with Inheritance

# Parent class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    # Method to show phone details
    def phone_info(self):
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}mAh"

    # Method to simulate charging
    def charge(self, amount):
        self.battery += amount
        return f"{self.model} charged! New battery capacity: {self.battery}mAh"

# Child class (Inheritance: Smartphone → GamingSmartphone)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        # Inherit from Smartphone
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    # Polymorphism: Overriding parent method
    def phone_info(self):
        return (f"{self.brand} {self.model} (Gaming Edition) | Storage: {self.storage}GB "
                f"| Battery: {self.battery}mAh | Cooling: {self.cooling_system}")

    # Extra method for gaming
    def play_game(self, game):
        return f"Playing {game} on {self.model} with {self.cooling_system} cooling system!"

# ---------- Testing the Classes ----------
# Create normal smartphone object
phone1 = Smartphone("Samsung", "Galaxy A54", 128, 5000)

# Create gaming smartphone object
gaming_phone = GamingSmartphone("Asus", "ROG 7", 256, 6000, "Liquid Cooling")

# Print details
print(phone1.phone_info())
print(phone1.charge(200))

print(gaming_phone.phone_info())
print(gaming_phone.play_game("Call of Duty"))


# Task2: Polymorphism Challenge 

# Parent class (for demonstration)
class Vehicle:
    def move(self):
        pass   # placeholder method (to be overridden)

# Child classes
class Car(Vehicle):
    def move(self):
        return "Driving"

class Plane(Vehicle):
    def move(self):
        return "Flying"

class Boat(Vehicle):
    def move(self):
        return "Sailing"

class Bicycle(Vehicle):
    def move(self):
        return "Pedaling"

# --- Testing Polymorphism ---
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    print(v.move())
