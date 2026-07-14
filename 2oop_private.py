class Account:
    def __init__(self, acc_no, acc_password):
        self.acc_no = acc_no
        self.__acc_password = acc_password

    def reset_password(self):
        print(self.__acc_password)

acc1 = Account("23145", "akash")
print(acc1.acc_no)
print(acc1.reset_password())

# class account:
#     def __init__(self,acc_no,acc_password):
#         self.acc_no = acc_no
#         self.__acc_passeord = acc_password

#     def reset_password(self):
#         print(self,__acc_password)

# acc1 = account("23145","akash")
# print(acc1.acc_no)
# print(acc1.reset_password())