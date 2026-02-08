from datetime import datetime
balance=10000
pin=1234
transactions=[]
attempts=0
blocked=False
while True:
    entered_pin=int(input("Enter your pin:" ))
    if blocked== True:
        print("your card has been blocked,try contacting the branch manager for unblocking")
        continue
    if attempts>2:
        blocked = True
    if entered_pin == pin:
        print('''
            1. withdrawl
            2. Deposit
            3. Balance check
            4. PIN change
          ''')
        option = int(input("select any one of the option above"))
        if option == 1:
            amount=int (input("enter the amount"))
            if amount % 100 == 0 and amount<=balance:
                print('take the cash')
                balance-=amount
                transactions.append(-amount)
            else:
                print("insufficient balance")
        elif option == 2:
            amount = int(input("feed the cash"))
            if amount % 100 == 0:
                print ('cash has been accepted')
                balance+=amount
                transactions.append(amount)
            else:
                print('feed only multiples of hundred')
        elif option == 3:
            now=datetime.now()
            date=now.strftime('%d/%m/%Y')
            time=now.strftime('%I:%M %p')
            print(f'''
            State bank of India
Date:{date}                                Time:{time}
transactions
''')
            for transaction in transactions:
                print(transaction)
            print('Available balance:',balance)
    else:
        print('Invalid pin,please try again')
        attempts=attempts+1

     


