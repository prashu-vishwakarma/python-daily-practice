# class Account:

#     def __init__(self, bal, acc):
#         self.balance = bal
#         self.account_no = acc 

#     def debit(self, amount):
#         self.balance -= amount
#         print("Rs ", amount, "was debited")
#         print("total amount ", self.get_balance())
    
#     def credit(self, amount):
#         self.balance += amount
#         print("Rs ", amount , "was credited")
#         print("total balance ", self.get_balance())

#     def get_balance(self):
#         return self.balance
    
# acc1 = Account(1000, 12345)
# acc1.debit(200)
# acc1.credit(500)

# In python Private attributes can't be accessed from outside the class
# if you acc so you need to create method in same class as a public then you can acc
 
class Account:

    def __init__(self, acc_no, acc_pass):
        self.__acc_no = acc_no     #private attribute
        self.__acc_pass = acc_pass  #private attribute

    def myAcc(self):   #no extra parameter acc
        print(self.__acc_no) # access private attribute

p1 = Account(123456, "abcd")
p1.myAcc()  # call the function
 
 