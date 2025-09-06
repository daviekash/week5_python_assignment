# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Child Class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # call parent constructor
        self.storage = storage
        self.battery = battery
    
    def make_call(self, contact):
        return f"Calling {contact}..."
    
    def charge(self, amount):
        self.battery += amount
        return f"Battery charged to {self.battery}%"

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", 60)
phone2 = Smartphone("Apple", "iPhone 15", "128GB", 40)

# Testing methods
print(phone1.device_info())  
print(phone1.make_call("Grace"))  
print(phone2.charge(30))  


# question 2


# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Child Class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # call parent constructor
        self.storage = storage
        self.battery = battery
    
    def make_call(self, contact):
        return f"Calling {contact}..."
    
    def charge(self, amount):
        self.battery += amount
        return f"Battery charged to {self.battery}%"

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", 60)
phone2 = Smartphone("Apple", "iPhone 15", "128GB", 40)

# Testing methods
print(phone1.device_info())  
print(phone1.make_call("Grace"))  
print(phone2.charge(30))  
