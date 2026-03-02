def atm(balance, withdrawals):
    messages=[]   #empty list to store all messages
    i=0

    while i<len(withdrawals):
        amount=withdrawals[i]

        if amount < 0 or amount == 0 or balance == 0 or balance < amount:
            messages.append(f"Insufficient funds for requested amount: {amount}")
        else:
            balance=balance-amount
            messages.append(f"Withdrawn: {amount}")

        i=i+1

    messages.append(f"Remaining Balance: {balance}")
    return messages

#Test
result=atm(2000, [500,1000,3000,50])
for m in result:
    print(m)
