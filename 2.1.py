class car:
  def __init__(self,make,model,year,color):
     self.make=make     #instance attribute
     self.model=model
     self.year=year
     self.color=color
     self.speed=0   #default value
#creating instances(objects)of car
car1=car("Toyota","camry",2022,"red")
car2=car("ford","mustang",2023,"black")
print(car1.make)#output:Toyota
print(car2.speed)#output:0
