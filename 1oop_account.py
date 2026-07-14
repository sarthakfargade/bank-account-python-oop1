class account:
   
    def __init__(self,balance,acc_no):
        self.balance = balance
        self.acc_no = acc_no
        
    def debit(self,amount):
        self.amount = amount
        self.balance -= amount
        print("Rs:",amount,"debited")
        print("total balance",self.balance)

    def credit(self,amount):
        self.amount = amount
        self.balance += amount
        print("Rs:",amount,"credited")
        print("total balance",self.balance)
    
    def get_balance(self):
        return self.balance
c1 = account(10000,43521)
print("account number",c1.acc_no )
print("account balance:",c1.balance)
c1.debit(1000)
c1.credit(3900)