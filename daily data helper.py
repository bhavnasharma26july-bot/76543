class data:
    def __init__(self,name='john',age=12):
        self.name=name
        self.age=age
    def show(self):
        print(f'your name is :{self.name},and your age is:{self.age}')  
    def __del__(self):
        print('code is finish')  
e1=data()
e1.show()
del e1  
data1=('john','maria')
for i,data in enumerate(data1,start=1):
    print(i,data)






























# fruits = ["Apple", "Banana", "Mango", "Orange"]

# for index, fruit in enumerate(fruits, start=1):

# print(index, fruit)

        