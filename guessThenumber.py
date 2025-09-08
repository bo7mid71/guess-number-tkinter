# step 1 make simple guess number game with python
from random import randint
"""

# guess the number
def guess_number():

    print('welcome to the game you have three life:')
    low = int(input('enter the lowest number:\n'))
    high = int(input('enter the highest number:\n'))
    life = 3
    number = randint(low,high)
    while life > 0:
        guess = int(input(f'enter your guess you have {life} rest:\n'))
        if guess == number:
            print('you win')
            break
        elif guess > number:
            life -= 1
            print('your guess is too high')
        else:
            life -= 1
            print('your guess is too low')
guess_number()"""
#step 2 turn it a graphical game with tkinter
import tkinter as tk

"""root = tk.Tk()
root.title("guess tyhe number")
root.geometry("400x300")
life = tk.Label(root, text='❤️3', font=("Arial", 10))
life.place(x=10, y=10)  
 
greeting = tk.Label(root, text='Welcom', font=('Arial',15))
greeting.pack(pady=10)
 
guess_label = tk.Label(root, text="Enter your guess:", font=("ARIAL",14))
guess_label.pack(pady=10)
guess_entry = tk.Entry(root,font=('arial',14))
guess_entry.pack(pady=10)
button = tk.Button(root,text='Check', font=("Arial",14))
button.pack(pady=10)"""
# step add game logic
lives = 3
number = randint(1,20)
def Check_guess():
    global lives 
    guess = int(guess_entry.get())#get text from entry 
    guess_entry.delete(0,tk.END)
    if guess == number:
        guess_label.config(text='you win')
        guess_entry.config(state="disabled")
        reset_button.pack(pady=10)
        button.pack_forget()
        
    else:
        lives -= 1
        life.config(text="❤️"+str(lives))
        if lives == 0:
            guess_label.config(text=f'game over ! Number was {number}')
            guess_entry.config(state="disabled")
            reset_button.pack(pady=10)
            button.pack_forget()
        elif guess >  number:
             guess_label.config(text=f"Too high ! lives left {lives}")
        else:
             guess_label.config(text=f'Too low ! lives left {lives}')

root = tk.Tk()
root.title("guess tyhe number")
root.geometry("400x300")
life = tk.Label(root, text='❤️3', font=("Arial", 10))
life.place(x=10, y=10)  
 
greeting = tk.Label(root, text='Welcom', font=('Arial',15))
greeting.pack(pady=10)
 
guess_label = tk.Label(root, text="Enter your guess:", font=("ARIAL",14))
guess_label.pack(pady=10)
guess_entry = tk.Entry(root,font=('arial',14))
guess_entry.pack(pady=10)
button = tk.Button(root,text='Check', font=("Arial",14))
button.pack(pady=10)
button.config(command=Check_guess)

#step 4 add restart system
def reset_game ():
    global number, lives
    number = randint(1,20)
    lives=3
    guess_label.config(text='Enter your guess')
    guess_entry.config(state="normal")
    button.pack(pady=10)
    reset_button.pack_forget()
reset_button = tk.Button(root,text="restart",font=("Arial",14),command=reset_game)
reset_button.pack_forget()
root.mainloop()