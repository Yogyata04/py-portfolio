class Student():
    id = 0
    name = 'Shiv'
    def getdata (R , n) :
        id = R
        name = n
    def show():
        print("Id :" , id)
        print("Name :" , name)

st1 = Student()
st2 = Student()
st1.getdata(1,'Y')
st2.getdata(2,'J')
st1.show()
st2.show()