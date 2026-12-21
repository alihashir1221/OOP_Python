'''Create account class with 2 attributes- balance and account number.
Create methods for debit, credit & printing the balance'''

class Account:
    def __init__(self, bl, accnum):
        self.balance = bl
        self.account = accnum
    
    #debit method
    def debit(self, amount):
        self.balance = self.balance - amount
        print("amount debited = ", amount)
        print("total balance =", self.get_balance())
    #credit method
    def credit(self, amount):
        self.balance = self.balance + amount
        print("amount credited = ", amount)
        print("total balance =", self.get_balance())
    #new balance
    def get_balance(self):
        return self.balance
acc1 = Account(10000, 12345)
acc1.debit(1000)
acc1.credit(50)