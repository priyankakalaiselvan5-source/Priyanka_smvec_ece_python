hallticket=input("have hall ticket?[yes/no]:")
attendance= int(input("enter the value:"))
idcard=input("have the card?[yes/no]:")
if hallticket=="yes":
    if attendance>=75:
        if idcard=="yes":
            print("enter the hall")
        else:
            print("no entry")
    else:
        ("no attendance")
else:
    print("no hallticket")
