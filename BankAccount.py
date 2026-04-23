import csv
from datetime import datetime


def createFile(name, email, balance, create_at, password):
    fieldnames = ["name", "email", "balance", "create at", "password"]
    file_empty = True  

    try:
        with open("data.csv", "r", encoding="utf-8") as f:
            if f.read(1):
                file_empty = False  
    except FileNotFoundError:
        file_empty = True  

    try:
        with open("data.csv", "a", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)

            if file_empty:
                writer.writeheader()  
                file_empty = False  

            writer.writerow({
                "name": name,
                "email": email,
                "balance": balance,
                "create at": create_at,
                "password": password,
            })

    except FileExistsError:
        with open("data.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

            writer.writerow({
                "name": name,
                "email": email,
                "balance": balance,
                "create at": create_at,
                "password": password,
            })


def existInData(name) :
    with open("data.csv", "r", encoding="utf-8") as f :
        reader = csv.DictReader(f)
        exist = False

        for row in reader :
            if name.capitalize() == row["name"] :
                exist = True
                break
        
        return exist

def updateBalance(name, new_balance):
    rows = []
    
    with open("data.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            if row["name"] == name:
                row["balance"] = str(new_balance)
            rows.append(row)

    with open("data.csv", "w", encoding="utf-8", newline="") as f:
        fieldnames = ["name", "email", "balance", "create at", "password"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(rows)

class BankAccount :
    currency = "mad"
    account_numbers = 0
    
    def __init__(self, name, email, balance, password) :
        BankAccount.account_numbers += 1

        if len(name) > 0:
            self.name = name
        else :
            print("name is empty !")

        if not existInData(self.name) :
            self.name = name.capitalize()
        else :
            raise ValueError("this account name already exist")

        
        # mail validation
        if "@" not in email:
            raise ValueError("Email must contain @")
        else :
            self.email = email

        self.balance = balance

        now = datetime.now()
        time = now.strftime("%D %I %p")

        self.create_at = time
        
        # password validation
        if len(password) == 4 :
            self.__password = password
        else :
            raise ValueError("password must be 4-digit 0000")

        self.__history = []

        createFile(self.name, self.email, self.balance, self.create_at, self.__password)

    
    # history getter
    @property
    def history(self) :
        return self.__history

    # password getter
    @property
    def password(self) :
        return self.__password
    
    # password setter
    # verification after modification
    @password.setter
    def password(self, value) :
        if len(value) == 4 and isinstance(value, int) :
            self.__password = value
        else :
            raise ValueError("password must be 4-digit 0000")

    def deposit(self, deposit_amount) :
        if deposit_amount > 10 :
            self.balance += deposit_amount
            self.history.append(f"+{deposit_amount}")

            updateBalance(self.name, self.balance)

            print(f"deposit successfully | your balance now : {self.balance}{BankAccount.currency}")
        else :
            raise ValueError(f"deposit amount must be minimum 10{BankAccount.currency}")
    
    def withdraw(self, withdraw_amount) :
        if withdraw_amount <= self.balance :
            self.balance -= withdraw_amount
            self.history.append(f"-{withdraw_amount}")

            updateBalance(self.name, self.balance)

            print(f"withdraw successfully | your balance now : {self.balance}{BankAccount.currency}")
        else :
            raise ValueError(f"This amount is not available")
    
    def display_info(self) :
        infos = {
            "Name" : self.name,
            "Email" : self.email,
            "Balance" : self.balance,
            "Password" : self.__password,
            "History" : self.__history,
            "Create at" : self.create_at,
        }
        print("-" * 20)
        for key,val in infos.items() :
            print(f"{key} : {val}")
        print("-" * 20)

    def get_balance(self) :
        print(f"balance : {self.balance}{self.currency}")
        return self.balance
    
    def check_password(self) :
        return f"Password : {self.password}"
    
    def change_password(self, new_pass) :
        if len(str(new_pass)) == 4 :
            self.__password = new_pass
        else :
            raise ValueError("password must be 4-digit 0000")

    def show_history(self) :
        deposit_history = []
        withdraw_history = []

        for i in self.__history :
            if "-" in i :
                withdraw_history.append(f"{i} {BankAccount.currency}")
            else :
                deposit_history.append(f"{i} {BankAccount.currency}")
        
        print()
        print(f"deposit history : {deposit_history}")
        print(f"withdraw history : {withdraw_history}")
        print()