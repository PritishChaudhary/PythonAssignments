loyalty_points=0    #global variable

def process_transactions(transactions: list[int]) -> int:
    total = sum(transactions)   #local variable to store sum of all customer transactions

    def apply_bonus():
        nonlocal total
        if total>1000:
            total=total+50   #bonus of 50 if total exceeds 1000

    apply_bonus()

    global loyalty_points                #access global variable
    loyalty_points=loyalty_points+total //100  # 1 point for every 100 spent
    return total                         #return final total including bonus


#Test
print("Customer1:", process_transactions([400,300,400]))   #total=1100, bonus 50 applies
print("Customer2:", process_transactions([500, 400]))      #total=900, no bonus
print("Customer3:", process_transactions([500,400,100]))   #total=1000, no bonus
print("Total Loyalty Points:", loyalty_points)             #1150//100 + 900//100 + 1000//100

