def atm(balance, withdrawals):
    messages=[]   #empty list to store all messages
    i=0

    while i<len(withdrawals):
        amount=withdrawals[i]

        if balance>=amount:
            balance=balance-amount
            messages.append(f"Withdrawn: {amount}")
        else:
            messages.append(f"Insufficient funds for requested amount: {amount}")

        i=i+1

    messages.append(f"Remaining Balance: {balance}")
    return messages

#Test
result=atm(2000, [500,1000,3000,50])
for m in result:
    print(m)
