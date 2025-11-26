while True:
    print("1.Credit")
    print("2.Debit")
    bal=10000
    n=int(input("enter the Credit/Debit"))
    amt=int(input("enter the amount"))
    if(n==1):
        if(amt>bal):
            print("no Sufficent bal")
            break
        else:
            print(f"Amount is Creditd{amt}")
            print(f"balance is{bal-amt}")
            break
    else:
        print(f"Amount is debited{amt+bal}")
        break