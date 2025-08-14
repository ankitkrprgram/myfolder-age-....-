# tkinter---->Design---->desktop application

import tkinter as tk

app = tk.Tk()

app.geometry("600x300")

app.title("My First Tkinter App")
app.config(background ="yellow")



lbl = tk.Label(app, text = "Hellow Ankit" ,font = ("robert",43,"bold"),fg = "red",bg = "darkgreen")

lbl.pack(fill = "x",pady=20,padx = 23,ipady=5,side ="top")
inpx = tk.Entry(app,font = ("robert",43,"bold"),fg = "red",bg = "lightblue")
inpx.pack()

btn = tk.Button(app,text ="Click me",font = ("robert",43,"bold"),fg = "red",bg = "darkgreen")
btn.pack(pady =30)




app.mainloop()

# methods to put wegits 
# 1) pack()-----> 

