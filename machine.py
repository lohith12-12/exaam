class InsufficientBalanceError(Exception):
    pass
try:
    Balance=float(input("enter accound balance:"))
    Withdrawal=float(input("enter withdrawal Amount"))
    remaining=Balance-Withdrawal 
    if remaining <1000:
        raise
    InsufficientBalanceError("minimum balance of $1000 must be maintained")
    else:
        print("Withdrawal Successful")
        print("Remaining Balance:$",remaining)
except InsufficientBalanceError as e:
        print("InsufficientBalanceError:",e)


    
