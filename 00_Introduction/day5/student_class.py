class Student:
   
  def __init__(self):
    # self.name = name
    # self.s_id = s_id
    self.name = []
    self.s_id = []

  

#     print(self.name)
#     print(self.s_id)

  def add_Student(self, name,s_id):
    self.name.append(name)
    self.s_id.append(s_id)
    print(f"Added Name: {name}")
    print(f"Added ID: {s_id}")

  def Display(self):
    print(f"Student Name: '{self.name}':")
    for name in self.name:
      print(f"- {name}")
    print(f"Student Id: '{self.s_id}':")
    for s_id in self.s_id:
      print(f"- {s_id}")
    
 
p1=Student()
p1.add_Student("islam",676)
p1.add_Student("Ahmed",6765)
p1.Display()
# p1 = Student(345697, "islam")
# p2=Student(366666645697, "isleeeeeeam")
# p1.Display()
# p2.Display()

# print(p1.name)
# print(p1.s_id)