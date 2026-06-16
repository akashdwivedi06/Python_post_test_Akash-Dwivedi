from abc import ABC,abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    @abstractmethod
    def pay(self):
        pass

class Gpay(payment):
    def pay(self):
        print("pay via Gpay")
    def receipt(self):
        print("thanks for using gpay")   


class Creditcard(payment):
    def pay(self):
        print("paid via cash")
    def receipt(self):
        print("thanks for using gpay")    

g = Gpay()
g.pay()   
g.receipt()
c = Creditcard()
c.pay() 
c.receipt    
