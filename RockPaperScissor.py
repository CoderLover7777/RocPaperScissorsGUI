from tkinter import *
import random

root = Tk()
root.title("Rock Paper Scissors")
root.configure(bg="light blue")
root.geometry("500x350")

def play(choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer = random.choice(choices)

    player_label.config(text="You: " + choice)
    computer_label.config(text="Computer: " + computer)

    if choice == computer:
        result = "Draw!"
    elif choice == "Rock" and computer == "Scissors":
        result = "You Win!"
    elif choice == "Paper" and computer == "Rock":
        result = "You Win!"
    elif choice == "Scissors" and computer == "Paper":
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(text=result)

title = Label(root, text="Rock Paper Scissors",
              bg="light blue", font=("Arial", 20))
title.pack(pady=20)

player_label = Label(root, text="You:",
                     bg="light blue")
player_label.pack(pady=5)

computer_label = Label(root, text="Computer:",
                       bg="light blue")
computer_label.pack(pady=5)

result_label = Label(root, text="Choose one!",
                     bg="light blue", font=("Arial", 14))
result_label.pack(pady=15)

rock = Button(root, text="Rock",
              command=lambda: play("Rock"),
              bg="brown", fg="white")
rock.place(x=80, y=230)

paper = Button(root, text="Paper",
               command=lambda: play("Paper"),
               bg="orange", fg="white")
paper.place(x=205, y=230)

scissors = Button(root, text="Scissors",
                  command=lambda: play("Scissors"),
                  bg="grey", fg="white")
scissors.place(x=330, y=230)

root.mainloop()