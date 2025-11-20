from bank_account import BankAccount


account = BankAccount("123", 1000)

account.withdraw(200)
print(account.balance)
account.deposit(1000000)
print(account.balance)

account2 = BankAccount("67", 67676767)

account2.withdraw(200)

print(account2.balance)
