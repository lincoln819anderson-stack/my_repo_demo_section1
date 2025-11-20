from bank_account import BankAccount

account=BankAccount("156", 200)
print(account)
account.withdraw(100)
print(account)
account2=BankAccount("111")
print(account2)
account2.deposit(500000)
print(account2)
print(account2.get_balance())