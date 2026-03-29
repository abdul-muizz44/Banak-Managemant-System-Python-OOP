import json
import random
import string
from pathlib import Path

class Bank:

    database = "data.json"

    @classmethod
    def load_data(cls):
        if Path(cls.database).exists():
            with open(cls.database,"r") as f:
                return json.load(f)
        return []

    @classmethod
    def save_data(cls,data):
        with open(cls.database,"w") as f:
            json.dump(data,f,indent=4)

    @staticmethod
    def generate_account():
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        sp = random.choice("!@#$%")
        acc = alpha+num+[sp]
        random.shuffle(acc)
        return "".join(acc)

    @classmethod
    def create_account(cls,name,age,email,pin):

        data = cls.load_data()

        acc = cls.generate_account()

        user = {
            "name":name,
            "age":age,
            "email":email,
            "pin":pin,
            "accountNumber":acc,
            "balance":0
        }

        data.append(user)

        cls.save_data(data)

        return acc

    @classmethod
    def find_user(cls,acc,pin):

        data = cls.load_data()

        for user in data:
            if user["accountNumber"]==acc and user["pin"]==pin:
                return user,data

        return None,data

    @classmethod
    def deposit(cls,acc,pin,amount):

        user,data = cls.find_user(acc,pin)

        if not user:
            return False,"User not found"

        user["balance"]+=amount

        cls.save_data(data)

        return True,user["balance"]

    @classmethod
    def withdraw(cls,acc,pin,amount):

        user,data = cls.find_user(acc,pin)

        if not user:
            return False,"User not found"

        if user["balance"]<amount:
            return False,"Insufficient balance"

        user["balance"]-=amount

        cls.save_data(data)

        return True,user["balance"]

    @classmethod
    def delete_account(cls,acc,pin):

        user,data = cls.find_user(acc,pin)

        if not user:
            return False

        data.remove(user)

        cls.save_data(data)

        return True