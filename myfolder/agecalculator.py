# calculator.py>....
from asyncio import current_task
import tkinter as tk

def CalculateAge():
    xy = agee.get()
    age = int(xy)
    new_age = 2025 - age
    showinfo.config(text =f"you are {new_age} years old")
    print("You are",new_age,"year old")

app = tk.Tk()

app.geometry("800x500")

app.title("Age Calculator App")
app.config(background = "cyan")

lbl1 = tk.Label(app, text = "Age Calculator" ,font = ("robert",23,"bold"),fg = "red",bg = "#2ff7c9",width =40)
lbl1.pack(fill = "x",pady=20,padx = 13,ipady=5,side ="top")

lbl2 = tk.Label(app,text="Year: ",font=("robert",12,"bold"),fg="darkgreen",bg="#F7DC6F",width=40)
lbl2.pack(fill = "x",pady=20,padx = 33,ipady=5,side ="top")
 
agee = tk.Entry(app,font = ("robert",43,"italic"),fg = "green",bg = "lightblue",width=10)
agee.pack(pady =15)


btn = tk.Button(app,text ="Cheak Age",font = ("robert",34,"bold"),command = CalculateAge,fg = "red",bg = "darkgreen")
btn.pack(ipadx =23)


showinfo = tk.Label(app,text ="",font = ("robert",34,"bold"),fg = "red",bg = "cyan")

showinfo.pack(pady =35)




app.mainloop()


