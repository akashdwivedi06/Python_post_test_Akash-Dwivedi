class BankAccount:
    def __init__(self):
        self.__balance = 10000
    
    def deposit(self, amount):
        self.__balance += amount
        print("New balance:", self.__balance)
    
    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print("Amount withdrawn:", amount)
            print("New balance:", self.__balance)
    
    def get_balance(self):
        print("Current balance:", self.__balance)

A1 = BankAccount()
A2 = BankAccount()

A1.get_balance()
A1.deposit(5000)
A1.withdraw(3000)
A1.withdraw(15000)
A1.get_balance()

A2.get_balance()
A2.deposit(2000)
A2.withdraw(8000)
A2.withdraw(6000)
A2.get_balance()