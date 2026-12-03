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