#Design a class that store the information of Student and display the same

class Student:
    id = 6122
    name = "Yogyata A. Chaubey"
    std = "SYIT / A"
    Address = "10. Pandurang Niwas Old Dombivli ,Dombivli(west), Kalyan, Thane "
    Phone = 9987004579
    DOB = "4 July,2003"
    Guardian = "Archana Chaubey"

s = Student()
print("Roll no.      :",s.id)
print("Name          :",s.name)
print("Address       :",s.Address)
print("Contact no.   :",s.Phone)
print("Date of Birth :",s.DOB)
print("Class         :",s.std)
print("Parent's name :",s.Guardian)