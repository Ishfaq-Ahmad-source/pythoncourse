"""Create account class with 2 attributes(Balance and Account_No), create methods for debit,
credit and print the balance?"""
class Account:
    def __init__(self,balance, account_no):
        self.balance = balance
        self.account_no = account_no
    def debit(self, amount): #method for debit
        self.balance -= amount
        print("Debited amount: ", amount)
    def credit(self, amount):
        print("Credited amount:", self.balance)
    def get_balance(self):
        return self.balance

account1 = Account(balance=100000, account_no="12345678")
print(account1.balance)
print(account1.account_no)
account1.debit(5000)
account1.credit(3000)
print(account1.get_balance())
