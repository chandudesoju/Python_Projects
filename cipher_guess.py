import random 

class CipherGuess :

    def __init__(self,name):
        self.player_name = name
        self.games_played = 0
        self.correct_guess = 0

    def start(self):  

        while True:

            self.__number= random.randrange(1,101)
            self.chances = 10

            while self.chances >= 1 :
                self.user_input= input("Enter a number between 1 & 100 : ")

                validation_result = self.input_validation()
                if validation_result is True:
                    pass
                elif validation_result == 'quit': 
                    return
                else :
                    continue

                self.chances -= 1
                
                if self.user_input == self.__number :
                    self.games_played += 1
                    self.correct_guess += 1
                    print(f"Correct Guess\nGames Statistics : \nGames played : {self.games_played}\nCorrect guesses : {self.correct_guess}\n")
                    break

                elif self.user_input < 1 or self.user_input > 100 :
                    print("Out of Range..!")
                    print(f"Chances left : {self.chances}\n")

                elif self.user_input < self.__number :
                    print("Your guess is smaller than the number")
                    print(f"Chances left : {self.chances}\n")

                elif self.user_input > self.__number :
                    print("Your guess is larger than the number")
                    print(f"Chances left : {self.chances}\n")
            else : 
                self.games_played += 1
                print(f"You have used all your attempts..\nCorrect number is {self.__number}")
                print(f"Game Statistics : \nGames played : {self.games_played}\nCorrect guesses : {self.correct_guess}\n")

            user_decision = input("Do you want to play again ? (yes or no) : ")
            if user_decision.lower() == 'yes' :
                pass
            else :
                break

    def validate_integer(self):
        try:
            self.user_input = int(self.user_input)
            return True
        except ValueError:
            return False

    def input_validation(self):

        if self.validate_integer():
            return True 

        elif self.user_input.lower() == 'quit':
            return 'quit'

        else :
            print(f"Invalid Input : {self.user_input}")
            print(f"Chances left : {self.chances}\n")

if __name__ == '__main__' :
    user1 = CipherGuess("Venkat")
    user1.start()