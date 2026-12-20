'''
    CLASS deep dive
    (1) ENCAPSULATION
    (2) INHERITANCE
    (3) POLIMORPHISM
'''

print("==========    ENCAPSULATION    ==========")
# ENCAPSULATION > public __private __protected

class Account():
    # state
    description = "The class makes bank accounts"
    
    # constructor
    def __init__(self, owner, amount):
        self.__owner = owner
        self.__amount = amount

    # methods
    def get_balance(self):
        print(f"the owner {self.__owner} has {self.__amount} USD")
        pass
    
    def deposit(self, amount):
        self.__amount += amount
        print(f"* {amount} USD deposited *")
    
    def withdraw(self, amount):
        self.__amount -= amount
        print(f"* {amount} USD withdrawn *")   
        
    @property
    def holder(self):
        return self.__owner     
    
    @holder.setter
    def holder(self, new_owner):
        print("change_ownership:", new_owner)
        self.__owner = new_owner
    
    def change_ownership(self, new_owner):
        print("change_ownership:", new_owner)
        self.__owner = new_owner
        
    
my_account = Account("Shawn", 1000)
my_account.get_balance()

print("- - - - - - - -")
my_account.deposit(4200)
my_account.withdraw(120)
my_account.get_balance()


print("- - - - - - - -")

try:
    result = my_account.__amount
    print("result:", result)
except Exception as err:
    print("No target state:", err)
    
    
print("Current owner before:", my_account.holder)

# my_account.change_ownership("Martin")

my_account.holder = "Martin"
print("Current owner after:", my_account.holder)