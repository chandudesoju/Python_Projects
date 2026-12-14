import hashlib
import time 

class AtmSimulator:
    
    def __init__(self):
        self.__pin_hash = None 
        self.acc_number = 12345678
        self.acc_balance = 0
        self.history = []

    def display_menu(self):
        print("1: Set New Pin")
        print("2: Change Pin")
        print("3: Withdraw Cash")
        print("4: Deposit Cash")
        print("5: Check Transaction History")
        print("6: Check Balance")

        while True:
            try:                
                user_input = int(input('\nEnter your choice : '))

                if user_input == 1:
                    self.pin_set()

                elif user_input == 2:
                    self.pin_change()

                elif user_input == 3:
                    self.cash_withdrawal()

                elif user_input == 4:
                    self.cash_deposit()

                elif user_input == 5:
                    self.transaction_history()

                elif user_input == 6:
                    self.balance_enquiry()

                else:
                    print("Invalid choice. Please select between 1-6.")
            except ValueError as exp:
                print(exp)

            user_input2 = input("\nDo you want to continue...(yes or no): ")
            if user_input2.lower() != 'yes' :
                return

    def pin_set(self):
        try :
            if self.__pin_hash is None :
                pin = input("\nCreate new pin : ")
                self.__pin_hash = hashlib.sha256(pin.encode()).hexdigest()
                print("pin has been set.")
        except Exception as exp:
            print(exp)

    def pin_authentication(self):
        self.chances  = 5
        if self.__pin_hash != None :
            while self.chances > 0:
                pin = input("\nEnter your current four digit pin : ")
                if self.__pin_hash == hashlib.sha256(pin.encode()).hexdigest() :
                    return True
                else :
                    self.chances -= 1
                    print("Incorrect pin, try again...")
            else :
                print("You have used all your attempts, try again after sometime...")
                return False
        else :
            print("please set your pin first...")

    def pin_change(self):
        if self.__pin_hash != None :
            if self.pin_authentication():
                pin = input("\nEnter your new pin : ")
                temp_pin = hashlib.sha256(pin.encode()).hexdigest()
                if temp_pin == self.__pin_hash :
                    print("Current pin matches your previous pin ,use different one.")
                else :
                    self.__pin_hash = temp_pin
                    print("pin successfully changed...")
        else :
            print("please set your pin first...")

    def cash_withdrawal(self):
        if self.pin_authentication() is True:
            pass
        else :
            return

        try:
            temp_amount = int(input('Enter Amount to Withdraw : '))
            if self.__validate_positive_amount(temp_amount):
                pass
            else: 
                return
            
            if temp_amount <= self.acc_balance:
                self.acc_balance -= temp_amount
                transaction = f'{temp_amount} Cash Withdrawn on {time.strftime("%d-%m-%Y %I:%M:%S %p")}'
                self.history.append(transaction)
                print("Cash Withdrawn Successfully...")
            else :
                print(f"Insufficient Balance : {self.acc_balance}...")
        except Exception as exp:
            print(exp)

    def cash_deposit(self):
        if self.pin_authentication() is True:
            pass
        else :
            return

        try :
            temp_amount = int(input('Enter Amount to Deposit : '))
            if self.__validate_positive_amount(temp_amount):
                pass
            else: 
                return
            
            if temp_amount > 100 :
                self.acc_balance += temp_amount
                transaction = f'{temp_amount} cash deposited on {time.strftime("%d-%m-%Y %I:%M:%S %p")}'
                self.history.append(transaction)
                print("Cash Deposited Successfully...")
            else :
                print("Invalid Amount...")
        except Exception as exp:
            print(exp)

    def transaction_history(self):
        if self.history:
            for transaction in self.history[-5:]:
                print(transaction)
        else:
            print("No transactions available.")
    
    def balance_enquiry(self):
        if self.pin_authentication():
            print(f'Available Balance : {self.acc_balance}')
        else:
            return

    def __validate_positive_amount(self,amount):
        if amount <= 0:
            print("Positive Amount Only Accepted...")
            return False
        else:
            return True

if __name__ == '__main__':
    user1 = AtmSimulator()
    user1.display_menu()