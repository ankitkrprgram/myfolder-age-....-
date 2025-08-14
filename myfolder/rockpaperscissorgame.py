from tkinter import *
import random

game = Tk()
game.geometry("500x500")
game.title("Rock Paper Scissor Game")
game.config(background="cyan")

computer_value = {"0": "Rock", "1": "Paper", "2": "Scissor"}

# Initialize scores
user_score = 0
computer_score = 0

def update_score_display():
    score_label.config(text=f"User: {user_score}  Computer: {computer_score}")

def reset_game():
    
    global user_score, computer_score
    btn1["state"] = "active"
    btn2["state"] = "active"
    btn3["state"] = "active"
    lbl1.config(text="User ")
    lbl3.config(text="Computer")
    lbl4.config(text="")
    
    
    
def button_disable():
    btn1["state"] = "disable"
    btn2["state"] = "disable"
    btn3["state"] = "disable"

def isrock():
    global user_score, computer_score
    c_v = computer_value[str(random.randint(0, 2))]
    if c_v == "Rock":
        match_result = "Match Draw"
    elif c_v == "Scissor":
        match_result = "User Win"
        user_score += 1
    else:
        match_result = "Computer Win"
        computer_score += 1
    lbl4.config(text=match_result)
    lbl1.config(text="Rock            ")
    lbl3.config(text=c_v)
    button_disable()
    update_score_display()

def ispaper():
    global user_score, computer_score
    c_v = computer_value[str(random.randint(0, 2))]
    if c_v == "Paper":
        match_result = "Match Draw"
    elif c_v == "Scissor":
        match_result = "Computer Win"
        computer_score += 1
    else:
        match_result = "User Win"
        user_score += 1
        
    lbl4.config(text=match_result)
    lbl1.config(text="Paper")
    lbl3.config(text=c_v)
    button_disable()
    update_score_display()

def isscissor():
    global user_score, computer_score
    c_v = computer_value[str(random.randint(0, 2))]
    if c_v == "Rock":
        match_result = "Computer Win"
        computer_score += 1
    elif c_v == "Scissor":
        match_result = "Match Draw"
    else:
        match_result = "User Win"
        user_score += 1
    lbl4.config(text=match_result)
    lbl1.config(text="Scissor")
    lbl3.config(text=c_v)
    button_disable()
    update_score_display()

# Game title
Label(game, text="Rock Paper Scissor", font="normal 30 bold", fg="blue").pack(pady=10)

# Score display
score_label = Label(game, text="User: 0  Computer: 0", font="normal 20 bold", fg="green",padx = 20,pady = 20)
score_label.pack()

frame = Frame(game)
frame.pack()

lbl1 = Label(frame, text="User", font=("robert", 23, "bold"), fg="red", bg="#fafa12",pady = 20)
lbl2 = Label(frame, text="VS ", font=("robert", 23, "bold"), fg="red",pady = 20)
lbl3 = Label(frame, text="Computer", font=("robert", 23, "bold"), fg="red", bg="#fafa12",pady = 20)

lbl1.pack(side=LEFT)
lbl2.pack(side=LEFT)
lbl3.pack()

lbl4 = Label(game, text="", font="normal 20 bold", width=15, borderwidth=2, relief="solid")
lbl4.pack(pady=20)

frame1 = Frame(game)
frame1.pack()

btn1 = Button(frame1, text="Rock", font=20, width=7, fg="blue", bg="yellow", command=isrock)
btn2 = Button(frame1, text="Paper", font=20, width=7, fg="blue", bg="yellow", command=ispaper)
btn3 = Button(frame1, text="Scissor", font=20, width=7, fg="blue", bg="yellow", command=isscissor)

btn1.pack(side=LEFT, padx=10)
btn2.pack(side=LEFT, padx=10)
btn3.pack(padx=10)

Button(game, text="Reset Game", font=20, fg="red", bg="black", command=reset_game).pack(pady=20)

game.mainloop()