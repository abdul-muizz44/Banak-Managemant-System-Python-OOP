'''
App Features

- Bank Account
- Deposit Money
- Withdraw money
- Details
- upadate Details
- Delete Account
'''

import json
import random
import string
from pathlib import Path

class Bank:
    database = "data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database) as file:
                data = json.load(file)
        else:
            print("No data file found, starting with an empty database.")
    except Exception as e:
        print(f"Error loading data: {e}")

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as file:
            file.write(json.dumps(cls.data))
    
    @classmethod
    def __accountgenrator(cls):
        alpha = random.choices(string.ascii_letters, k = 3)
        num = random.choices(string.digits, k = 3)
        spchar = random.choices("!@#$%^&*", k = 1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)

    def createAccount(self):
        print("Creating account...")
        info = {
            "name" : input("Enter your name: "),
            "age" : int(input("Enter your age: ")),
            "email": input("Enter your email: "),
            "pin" : input("Enter your 4 digit pin: "),
            "accountNumber" : Bank.__accountgenrator(),
            "balance" : 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("You can not create your account")
        else:
            print("Account has been created successfully")
            for key,value in info.items():
                print(f"{key} : {value}")
            print("Plese note down your account number.")

            Bank.data.append(info)
            
            Bank.__update()
    
    def depositMoney(self):
        print("Depositing money...")
        accnumber = input("Enter your Account number: ")
        pinnumber = input("Enter your PIN: ")

        userdata = [i for i in Bank.data if i['accountNumber'] == accnumber and i["pin"] == pinnumber]

        if userdata == False:
            print("No user Found")
        else:
            amount = int(input("Enter your amount to deposit: "))
            if amount > 10000 or amount < 0:
                print("Sorry you can not deposit money more than 10K.")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print(f"Amount Deposited, your current balance is {userdata[0]['balance']}")
    
    def withdrawMoney(self):
        print("Withdrawing money...")
        accnumber = input("Enter your Account number: ")
        pinnumber = input("Enter your PIN: ")

        userdata = [i for i in Bank.data if i['accountNumber'] == accnumber and i["pin"] == pinnumber]

        if userdata == False:
            print("No user Found")
        else:
            amount = int(input("Enter your amount to withdraw: "))
            if userdata[0]['balance'] < amount or amount < 0:
                print("Sorry you don't have enough money.")
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print(f"Amount withdrew, your current balance is {userdata[0]['balance']}")

    def viewDetails(self):
        print("Viewing account details...")
        accnumber = input("Enter your Account number: ")
        pinnumber = input("Enter your PIN: ")

        userdata = [i for i in Bank.data if i['accountNumber'] == accnumber and i["pin"] == pinnumber]

        if not userdata:
            print("No user Found")
        else:
            print("Your information are... \n\n\n")
            for i in userdata[0]:
                print(f"{i} = {userdata[0][i]}")
    
    def updateDetails(self):
        print("Updating account details...")

        accnumber = input("Enter your Account number: ")
        pinnumber = input("Enter your PIN: ")

        userdata = [i for i in Bank.data if i['accountNumber'] == accnumber and i["pin"] == pinnumber]

        if not userdata:
            print("No user Found")
            return

        user = userdata[0]

        print("You cannot change age, balance and account number.")
        print("Fill details to change or press Enter to skip.")

        name = input("Enter new name or press Enter to skip: ")
        email = input("Enter new email or press Enter to skip: ")
        pin = input("Enter new PIN or press Enter to skip: ")

        if name != "":
            user["name"] = name

        if email != "":
            user["email"] = email

        if pin != "":
            if len(pin) == 4:
                user["pin"] = pin
            else:
                print("PIN must be 4 digits")

        Bank._Bank__update()
        print("Details updated successfully.")
    
    def deleteAccount(self):
        print("Deleting account...")

        accnumber = input("Enter your Account number: ")
        pinnumber = input("Enter your PIN: ")

        userdata = [i for i in Bank.data if i['accountNumber'] == accnumber and i["pin"] == pinnumber]

        if not userdata:
            print("No user Found")
        else:
            check = input("press y if you actually want to delete the account or press n [y/n] : ")
            if check.lower == 'n':
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account deeteed successfully...")
                Bank.__update()

    
    def exitApplication(self):
        print("Exiting application...")



user = Bank()

print("Press 1 to create an account ")
print("Press 2 to depositing the money in account")
print("Press 3 to withdraw the money from account")
print("Press 4 to view account details")
print("Press 5 to update account details")
print("Press 6 to delete an account")
print("Press 7 to exit the application")

check = int(input("Tell Your responce:- "))

if check == 1:
    user.createAccount()
elif check == 2:
    user.depositMoney()
elif check == 3:
    user.withdrawMoney()
elif check == 4:
    user.viewDetails()
elif check == 5:
    user.updateDetails()
elif check == 6:
    user.deleteAccount()
elif check == 7:
    user.exitApplication()
else:
    print("Invalid input, please try again.")