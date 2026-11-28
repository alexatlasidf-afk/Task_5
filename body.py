
class Body:
    
    def __init__(self,mass,specific_heat,temperature):

        if mass <=0:
            raise ValueError("Mass must be greater then 0!")
        if specific_heat <=0:
            raise ValueError("Specific heat must be greater then 0!")
        if temperature <=0:
            raise ValueError("Temperature must be greater then 0!")

        self.mass = mass
        self.specific_heat = specific_heat
        self.temperature = temperature


    def add_heat(self,heat):
        delta_T = heat/(self.mass * self.specific_heat)
        self.temperature += delta_T
        return self.temperature

if __name__ == "__main__":
    body1 = Body(100,0.15,200)
    print(body1.add_heat(20))
    print(body1.add_heat(-40))

       