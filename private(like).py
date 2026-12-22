class Account:
    def __init__(self, acc_num, acc_pass):
        self.acc_num = acc_num
        self.__acc_pass = acc_pass
    def reset_pass(self):
        print(self.__acc_pass)          #This will run as it is inside class.
acc1 = Account("12345", "abcde")
print(acc1.acc_num)
print(acc1.__acc_pass)                  #This will not execute as it is outside class.