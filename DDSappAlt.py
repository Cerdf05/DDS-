"""My version of the app, its rewritten using with a lot of it basically being the work we did in class.
   All that's left to be done is to get the GUI for this working
"""

array2D = [ # we get their name, the speed they were doing, and the status
["John", 65, "unpaid"],
["Alex", 88, "unpaid"]
    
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


def handleTicket(array2D): # you shouldn't use "While True:" here
    driverName = input("Enter your name:")
    driverRow = lookup(array2D, driverName) 


    if driverRow == -1:
        print("No ticket found.")
    else:
        print("Speed:", array2D[driverRow][speed])
        fine = ticketcost(array2D[driverRow][speed])
        print(f"fine:", fine)
        print("Status:", array2D[driverRow][status])

        choice = input(
                "What do you want to do? \n" #if theres time, i'd like to add a followup option to add a question about choosing a court date
                "1: pay right now \n"
                "2: Go to court \n"
                )
        if choice == "1":
            array2D[driverRow][status] = "paid"
            print("You have paid the fine")
        elif choice == "2":
            array2D[driverRow][status] = "court"
            print("You have decided to go to court")
        else:
            print("Unknown choice.")
            

def checkStatus(array2D):
    driverName = input("Enter your name: ")
    driverRow = lookup(array2D, driverName)

    if driverRow == -1:
        print("No ticket found.")
    else:
        print("Status:", array2D[driverRow][status])
#main menu
while True:
    choice = input(
        "1: Act \n"
        "2: Check Status \n"
        "X: Exit \n"
    )
    if choice == "1":
        handleTicket(array2D)
    elif choice == "2":
        checkStatus(array2D)
    elif choice == "X":
        break
    else:
        print("Unknown choice.")
        continue
