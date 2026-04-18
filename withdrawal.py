def atm_witdrawal(withdrawal_amount):
    current_balance = 5000

    if(withdrawal_amount<=0):
        print("Error: Withdrawal amount is greater than 0")
        return False

    if(withdrawal_amount % 500 !=0 ):
        print ("Error: withdrawal amount must be multiple of 500")
        return False
    
    if(withdrawal_amount > current_balance):
        print("Error: insufficient balance in account ")
        return False
    
    remaining_balance = current_balance - withdrawal_amount;
    print("withdrawal successfull remain balance:{remaining_balance}")
    return True

amount = int(input("enter amount for witdrawal"))
result = atm_witdrawal(amount)
if(result):
    print("ATM transaction completed successfuly")




    