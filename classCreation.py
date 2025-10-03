
# Create a class called BankAccount

class Bank_Account:     # header of a class
    ac_type = 'Savings' # class variable
    
    def __init__(self, balance=0):   # constructor
        self.__balance = balance     # private instance variable
        
    
    def deposit(self, amount):
        self.__balance += amount
        return f"You have deposited {amount} successfully.\nTotal balance is {self.__balance}"
    
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            return f"You have withdrawn {amount} successfully.\nTotal balance is {self.__balance}"
        else:
            raise ValueError("Insufficient Funds.")
        

    def __str__(self):
        return f"Balance: {self.__balance}"
         
     
     
# # Object / Instance    
# ba1 = Bank_Account(500)
# print(ba1.deposit(300))
# print(ba1.withdraw(150))

# ba2 = Bank_Account(1000)
# print(ba2.deposit(700))

# print(ba2.withdraw(670))
# print(ba2.withdraw(1500))
