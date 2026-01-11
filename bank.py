class User:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        self.taka=0
    
    def show(self):
        print(f"{self.name} , You Hava {self.taka}")

    def add_money(self,amount):
        if amount>0:
            self.taka+=amount
            print(f"Add money successful")
    def withdraw(self,amount):
        if self.taka>amount:
            self.taka-=amount
            print(f"{amount} Withdraw successfull")
        else:
            print(f"You dont have that {amount} of money")
    
# shagor=User("shagor",24)
# shagor.show()
# shagor.add_money(10000)
# shagor.show()
# shagor.withdraw(200)
# shagor.show()

shagor=input("Enter Your Name - ")
age=int(input("Enter you Age - "))
user=User(shagor,age)

while True:
    print("1. show \n2. add \n3.withdraw \n4. exit")
    a=int(input("Enter Your Choice _ "))

    if a==1:
        user.show()
    elif a==2:
        b=int(input("Enter Amount - "))
        user.add_money(b)
    elif a==3:
        c=int(input("Enter Withdraw Amount - "))
        user.withdraw(c)
    else:
        break



        