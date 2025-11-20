class Student:

 def __init__(self,fname,lname,id, energy_level=10):
  
  self.fname=fname
  self.lname=lname
  self.id=id
  self.energy_level=energy_level

 def __str__(self):
  return f"{(self.fname)} {(self.lname)} student id is {(self.id)} and energy level is {(self.energy_level)}"
 
 def greeting(self):
  print(f"{(self.fname)} {(self.lname)} says hello!")

 def take_exam(self):
  self.energy_level-=1

 def get_energy_level(self):
  return self.energy_level