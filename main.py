import tkinter as tk
from tkinter import messagebox
import random

class RockPaperScissorsGame:
    def __init__(self,root):
        self.root = root
        self.root.title("Rock Paper Scissors Game")
        self.root.geometry("400x400")
        self.root.config(bg="#34495e") 

        #title label
        tk.Label(root, text="🎮 Rock Paper Scissors 🎮", font=("Arial", 18, "bold"),bg="orange").pack(pady=10)

        #instruction label
        tk.Label(root, text="Choose your weapon 🪡 : ",font=("Arial",12),bg="yellow").pack(pady=5)

        #buttons
        tk.Button(root, text="Rock✊🏻",fg="black",width=15,command=lambda: self.play("Rock")).pack(pady=5)
        tk.Button(root, text="Paper✋🏻",fg="black",width=15,command=lambda: self.play("Paper")).pack(pady=5)
        tk.Button(root, text="Scissors✌🏻",fg="black",width=15,command=lambda: self.play("Scissors")).pack(pady=5)

    #method to play the game
    def play(self, user_choice):
        computer_choice = random.choice(["Rock","Paper","Scissors"])

        result = ""

        if user_choice == computer_choice:
            result = "It's a tie!"
        elif (
            (user_choice == "Rock" and computer_choice == "Scissors") or
            (user_choice == "Paper" and computer_choice == "Rock") or
            (user_choice == "Scissors" and computer_choice == "Paper")
        ):
            result = "You won! 🥳"
        else:
            result = "Computer Won 🤖"
        
        messagebox.showinfo(
            "Game Result",
            f"You chose : {user_choice}\nComputer chose : {computer_choice}\n\n{result}"
        )

#run the main loop
if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissorsGame(root)
    root.mainloop()