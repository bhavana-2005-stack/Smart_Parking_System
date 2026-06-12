from abc import ABC,abstractmethod
class Vehicle():
    def __init__(self,lic_plate,owner_name):
        self.__lic_plate=lic_plate
        self.__owner_name=owner_name
    def get_lic_plate(self):
        return self.__lic_plate
    def set_lic_plate(self,lic_plate):
        self.__lic_plate=lic_plate
    def get_owner_name(self):
        return self.__owner_name
    def set_owner_name(self,owner_name):
        self.__owner_name=owner_name
    def display(self):
        print("License plate:",self.__lic_plate)
        print("owner name:",self.__owner_name)
class Bike(Vehicle):
    def __init__(self,lic_plate,owner_name,helmet_req=True):
        super().__init__(lic_plate,owner_name)
        self.helmet_req=helmet_req
    def display(self):
        super().display()
        print("Helmet req:",helmet_req)
class Car(Vehicle):
    def __init__(self,lic_plate,owner_name,seats):
        super().__init__(lic_plate,owner_name)
        self.seats=seats
    def display(self):
        super().display()
        print("seats:",seats)
class SUV(Vehicle):
    def __init__(self,lic_name,owner_name,four_wheel_drive=True):
        super().__init__(lic_name,owner_name)
        self.four_wheel_drive=four_wheel_drive
    def display(self):
        super().display()
        print("4 wheel drive:",self.four_wheel_drive)
class Truck(Vehicle):
    def __init__(self,lic_plate,owner_name,max_cap=500)
        super().__init__lic_plate,owner_name)
        self.max_cap=max_cap
    def display(self):
        super().display()
        print("max load cap:",max_cap)
class ParkingSpot:
    size_map={"s":1,"m":2,"l":3,"xl":4}
    vehicle_map={"bike":1,"car":2,"suv":3,"truck":4}
    def __init__(self,spot_id,size):
        self.spot_id=spot_id
        self.size=size
        self.vehicle=None
    def assign_vehicle(self,vehicle):
        req_size=ParkingSpot.vehicle_map[type(vehicle).__name__]
        if ParkingSpot.size_map[self.size]>=req_size and self.vehicle is None:
            self.vehicle=vehicle
            self.start_time=time.time()
            return True
        return False
    def remove_vehicle(self)
        if self.vehicle:
            parked_vehicle=self.vehicle
            self.vehicle=None
            end_time=time.time()
            hours=max(1,int((end_time-self.start_time)//3600+1))
            return parked_vehicles,hours
        return None,0
class ParkingLot:
    def __init__(self):
        self.spots=[]
    def add_spot(self,spot):
        self.spots.append(spot)
    def show_spots(self):
        for spot in self.spots:
            spot.show_status()
    def park_vehicle(self,vehicle):
        for spot in self.spots:
            if spot.assign_vehicle(vehicle):
                print("Parked at spot:",spot.spot_id)
                return True
            print("No spot available")
            return False
    def unpark_vehicle


    





