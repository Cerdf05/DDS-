# Look over my code I made here for any mistakes please, or what can/should be altered.
# The code looks good, the core of it seems to be finished, we just need some decoration and polish which is what ill can do a lot of - Robert
import math
import tkinter as tk


Ticket_Amount = 50.00
Per_MPH = 10.00
Speed_Threshold = 50
Over_Speed = 51


def calculate_ticket():
    driver_name = name_entry.get().strip() or "Driver"

    try:
        speed = float(speed_entry.get())
    except ValueError:
        result_label.config(text="Enter a valid number for speed.")
        return

    if not math.isfinite(speed) or speed < 0:
        result_label.config(text="Speed must be a non-negative number.")
        return

    if speed <= Speed_Threshold:
        status = f"{driver_name} was within the speed limit. No ticket!"
    else:
        if speed <= Over_Speed:
            total_ticket = Ticket_Amount
        else:
            extra_mph = speed - Over_Speed
            total_ticket = Ticket_Amount + extra_mph * Per_MPH

        status = f"{driver_name}'s Ticket Total: ${total_ticket:,.2f}"

    result_label.config(text=status)


myapp = tk.Tk()
myapp.title("Speeding Ticket Calculator")
myapp.geometry("350x260")

frame = tk.Frame(myapp, bd=1, relief=tk.SUNKEN)
frame.pack(padx=20, pady=20, fill="both", expand=True)

tk.Label(frame, text="Driver Name:").pack(anchor="w", padx=10, pady=(10, 0))
name_entry = tk.Entry(frame, width=30)
name_entry.pack(padx=10, pady=(0, 10))

tk.Label(frame, text="Recorded Speed (mph):").pack(anchor="w", padx=10)
speed_entry = tk.Entry(frame, width=30)
speed_entry.pack(padx=10, pady=(0, 10))

calc_button = tk.Button(frame, text="Calculate Ticket", command=calculate_ticket)
calc_button.pack(padx=10, pady=5)

result_label = tk.Label(frame, text="", wraplength=280, justify="center")
result_label.pack(padx=10, pady=10)

myapp.mainloop()








from tkinter import *

myapp = Tk() #create a window 
myapp.title("Speeding Ticket ")
myapp.geometry("300x250")
frame = Frame(myapp, bd=1, relief=SUNKEN) #create the frame
frame.pack(padx=20, pady=20)   #put the frame in
#########
Label(frame,text='Your Speed:').pack(padx=10, pady=10)
weightbox = Entry(frame,width=20) #create text box
weightbox.pack()
Label(frame,text='Ticket Amount:').pack(padx=10, pady=10)
heightbox = Entry(frame,width=20) #create text box
heightbox.pack()
# I need to make a second frame, first one to enter your name, the next for your speed and ticket amount. Then I need to make a button that will calculate the ticket amount based on the speed entered. The ticket amount will be displayed in a label below the button.

def calculate_ticket():
	try:
		float(weightbox.get())  # Validate the entered speed.
		ticket_amount = float(heightbox.get())
	except ValueError:
		result_label.config(text="Enter valid numbers for speed and ticket amount.")
		return

	result_label.config(text=f"Ticket Amount: ${ticket_amount:.2f}")

result_label = Label(frame, text="")
result_label.pack()

calc_button = Button(frame, text="Calculate Ticket", command=calculate_ticket)
calc_button.pack(padx=10, pady=10)



########
myapp.mainloop()



#Code from google 
import tkinter as tk
from tkinter import messagebox

# Constants for the ticket rules
SET_TICKET_AMOUNT = 50.00
PER_MPH_FEE = 5.00
SPEED_THRESHOLD = 50


def calculate_ticket():
  try:
    # Get values from the input boxes
    driver_name = name_entry.get().strip() or "Driver"
    speed = float(speed_entry.get())

    # Calculate the ticket based on your rules
    if speed <= SPEED_THRESHOLD:
      total_ticket = 0.00
      status = f"{driver_name} was within the speed limit. No ticket!"
    elif speed <= 51:
      total_ticket = SET_TICKET_AMOUNT
      status = f"{driver_name}'s Ticket Total: ${total_ticket:,.2f}"
    else:
      extra_mph = speed - 51
      total_ticket = SET_TICKET_AMOUNT + (extra_mph * PER_MPH_FEE)
      status = f"{driver_name}'s Ticket Total: ${total_ticket:,.2f}"

    # Update the result label on the screen
    result_label.config(text=status)

  except ValueError:
    messagebox.showerror(
        "Invalid Input", "Please enter a valid number for speed."
    )


# --- Set up the GUI Window ---
window = tk.Tk()
window.title("Speeding Ticket Calculator")
window.geometry("350x230")
window.config(padx=20, pady=20)

# Driver Name Input (Defaulting to Mia)
tk.Label(window, text="Driver Name:").pack(anchor="w")
name_entry = tk.Entry(window, width=30)
name_entry.insert(0, "Mia")
name_entry.pack(pady=(0, 10))

# Speed Input
tk.Label(window, text="Recorded Speed (mph):").pack(anchor="w")
speed_entry = tk.Entry(window, width=30)
speed_entry.pack(pady=(0, 15))

# Calculate Button
calc_button = tk.Button(
    window, text="Calculate Ticket", command=calculate_ticket
)
calc_button.pack(pady=(0, 15))

# Result Display
result_label = tk.Label(window, text="", font=("Arial", 11, "bold"))
result_label.pack()

# Run the application
window.mainloop()

