class Account:
    def __init__(self,name,password,balance):
        self.name=name
        self.password=password
        self._balance=balance

    def Deposit(self,amount):
        self._balance+=amount
        print("Amount Deposited Succesfully")

    def show_balance(self):
        print("Current Balance: ",self._balance)

    def check_password(self,password):
        return self.__password==password

class SavingAccount(Account):
    min_balance=500
    def withdraw(self,amount):
        if self._balance-amount>= self.min_balance:
            self._balance-=amount
            print("Withdraw Succesfull")
        else:
            print("Withdraw Denied")

class CurrentAccount(Account):
    def withdraw(self,amount):
        if amount<=self._balance:
             self._balance-=amount
             print("Withdraw Succesfull")
        else:
            print("Insufficent Balance ")
class Bank:
    Data=[]
    @classmethod
    def createAccount(cls):
        print("1: Saving Account")
        print("2: Current Account")
        value=input("Choose Account Type:-")

        name=input("Enter Name:-")
        password=input("Create Pasword :-")
        balance=int(input("Deposit Intial Amount :- "))

        if value=="1":
            acc=SavingAccount(name,password,balance)
            print("Account Created Succesfully ")
        elif value=="2":
            acc=CurrentAccount(name,password,balance)
        else:
            print("Invalid Option ")

        cls.Data.append(acc)
    
    @classmethod
    def find_Account(cls,name,password):
        for acc in cls.Data:
            if acc.name==name and acc.password==password:
                return acc
        return None
    
def menu():
    while True:
        print("====BANK MANAGEMENT SYSTEM===")
        print("1: CREATE ACCOUNT ")
        print("2: DEPOSIT AMOUNT")
        print("3: WITHDRAW AMOUNT")
        print("4: CHECK BALANCE")
        print("5: EXIT")

        value=input("Enter One Option :")
        if value=="1":
            Bank.createAccount()

        elif value=="2":
            name=input("Enter Account Holder Name:-")
            password=input("Enter Password:-")

            acc=Bank.find_Account(name,password)

            if acc:
                amount=int(input("Enter Deposit Amount:-"))
                acc.Deposit(amount)
            else:
                print("Account not found ")
        elif value=="3":
            name=input("Enter Account Holder Name:-")
            password=input("Enter Password :-")
            acc=Bank.find_Account(name,password)

            if acc:
                amount=int(input("Enter Withdraw Amount :-"))
                acc.withdraw(amount)
            else:
                print("Account Not Found ")
        elif value=="4":
            name=input("Enter Account Holder Name:-")
            password=input("Enter Password :-")
            acc=Bank.find_Account(name,password)
            
            if acc:
                acc.show_balance()
            else:
                print("Account Not Found ")
        elif value=="5":
            print("Thank You for using Visit Again")
            break
        else:
            print("Please Enter Correct Option ")
if __name__== "__main__":
    menu()

