import tkinter as tk
from datetime import datetime
from calendar import monthrange

def CalculateAge():
    try:
        day = int(age1.get())
        month = int(age2.get())
        year = int(age3.get())
        birthdate = datetime(year, month, day)
        today = datetime.now()
        
        years = today.year - birthdate.year
        
        if today.month > birthdate.month:
            months = today.month - birthdate.month
        elif today.month < birthdate.month:
            years -= 1
            months = 12 + today.month - birthdate.month
        else:  # same month
            months = 0
        
        if today.day >= birthdate.day:
            days = today.day - birthdate.day
        else:
            months -= 1
            if months < 0:
                months = 11
                years -= 1
            # Get the number of days in the previous month
            last_day = monthrange(today.year, today.month - 1 if today.month > 1 else 12)[1]
            days = last_day - birthdate.day + today.day
            
        showinfo.config(text=f"{years}yrs {months}months {days}days")
    except ValueError:
        showinfo.config(text="Invalid date!")

app = tk.Tk()
app.geometry("600x400")
app.config(bg="#5AE4F6")
app.title("Age Calculator")

lbl1 = tk.Label(app, text="The Age Calculator", font=("robert", 20), fg="red", bg="#5AE4F6")
lbl2 = tk.Label(app, font=("robert", 20), text="Enter your birthday: day - month - year", fg="blue",bg="#F7F319")

# Labels for input
l_d = tk.Label(app, text="Date:", font=("robert", 15, "bold"), fg="darkgreen",bg="#F7F319")
l_m = tk.Label(app, text="Month:", font=("robert", 15, "bold"), fg="darkgreen", bg="#F7F319")
l_y = tk.Label(app, text="Year:", font=("robert", 15, "bold"), fg="darkgreen", bg="#F7F319")

# Entry fields
age1 = tk.Entry(app, font=("robert", 15),width=12)
age2 = tk.Entry(app, font=("robert", 15),width=12)
age3 = tk.Entry(app, font=("robert", 15),width=12)

# Calculate button
btn = tk.Button(app, text="Calculate Age", font=("robert", 15, "bold"),bg="#F7F319", command=CalculateAge)

# Labels to display result
lbl3 = tk.Label(app, text="The Calculated Age is: ", font=("robert", 15, "bold"), fg="darkgreen", bg="#F7F319")
showinfo = tk.Label(app, text="", width=20, height=0, font=("robert", 15, "bold"), fg="red", bg="#deebe6")

# Place widgets
lbl1.place(x=70, y=5)
lbl2.place(x=10, y=40)
l_d.place(x=100, y=90)
l_m.place(x=100, y=125)
l_y.place(x=100, y=160)
age1.place(x=180, y=90)
age2.place(x=180, y=125)
age3.place(x=180, y=160)
btn.place(x=140, y=210)
lbl3.place(x=10, y=270)
showinfo.place(x=250, y=270)

app.mainloop()