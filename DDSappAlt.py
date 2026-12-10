"""My version of the app, its rewritten using with a lot of it basically being the work we did in class.
  basically done now, with deco and stuff
"""

from tkinter import *

myapp = Tk() # create a window
myapp.title("DDS App")
myapp.geometry("640x480")
myapp.config(padx=20, pady=20, bg="white")
frame = Frame(myapp,bd=1,relief='flat', bg="white") # create the frame
frame.pack() # put the frame inside
font=("verdana", 11, "normal")

Label(frame, text="DDS Ticket Calculator",font=("Verdana", 14, "normal"), bg="white",).pack(pady=(10, 0))


resultLabel = Label(text=" ", bg="white",)
resultLabel.pack()

#from the other file

Label(frame, text="Driver Name:",font=("verdana", 11, "normal"), bg="white",).pack(anchor="w")
name_entry = Entry(frame, width=30)
name_entry.insert(0, "")
name_entry.pack(pady=(0, 10))

#if theres time, we should also have them type in their license plate number
array2D = [ # we get their name, the speed they were doing, and the status
["John", 65, "unpaid"],
["Alex", 88, "unpaid"],
["Joe", 66, "unpaid"],
["Kevin", 97, "unpaid"],
["Andrea", 49, "unpaid"],
["Jordan", 95, "court"],
["Bob", 101, "unpaid"],
    
]


name = 0
speed = 1
status = 2


def lookup(array2D, nameLookup):
    for row in range(len(array2D)):
        if array2D[row][name] == nameLookup:
            return row
    return -1



def ticketcost(speed):   
    if speed <= 75:
        return 0
    elif speed <= 80:
        return 25
    elif speed <= 84:
        return 100
    elif  speed <  89:
        return 125
    elif speed <  94:
        return 150
    elif speed < 96:
        return 500
    else:
        return "Court Required"


current_row = -1

def look_up():
    global current_row
    driverName = name_entry.get()              
    current_row = lookup(array2D, driverName)   

    if current_row == -1:
        resultLabel.config(text="No ticket found.",font=("verdana", 11, "normal"), bg="white",)  
    else:
        fine = ticketcost(array2D[current_row][speed])
        resultLabel.config(text=f"Speed: {array2D[current_row][speed]}, Fine: {fine}, Status: {array2D[current_row][status]}",font=("verdana", 11, "normal"))
        payButton.config(state="normal")
        courtButton.config(state="normal")

def pay():
    global current_row
    if current_row == -1:
        resultLabel.config(text="Look up a driver first.")
    else:
        array2D[current_row][status] = "paid"
        resultLabel.config(text="You have paid the fine.")
        payButton.config(state="disabled")
        courtButton.config(state="disabled")

def court():
    global current_row
    if current_row == -1:
        resultLabel.config(text="Look up a driver first.")
    else:
        array2D[current_row][status] = "court"
        resultLabel.config(text="You have decided to go to court.")
        payButton.config(state="disabled")
        courtButton.config(state="disabled")

########
calcButton = Button(frame, text="Check Status", font=("verdana", 11, "normal"), bg="white", command=look_up)
calcButton.pack(pady=(0, 15))

Label(frame, text="What do you want to do?",font=("verdana", 11, "normal"), bg="white").pack(pady=(10, 0))

payButton = Button(frame, text="Pay the fine", command=pay, state="disabled", font=("verdana", 11, "normal"), bg="white")
payButton.pack(side="left", padx=5)
courtButton = Button(frame, text="Go to Court", command=court, state="disabled", font=("verdana", 11, "normal"), bg="white")
courtButton.pack(side="left", padx=5)

myapp.mainloop()
