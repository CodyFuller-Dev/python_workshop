#[!]This program keeps track of machine service data**

#this grabs the current date 
import datetime
#attaches the MacOS toolbox and everything that goes along with it
import os
#makes the python script self aware of its own location on the computer
import sys

#gives the coordinates to where to create/save the machine logs
#uses os. to work with MacOS 
base_path = os.path.dirname(os.path.abspath(sys.argv[0]))

#lists the actual machines the operator may choose from
valid_machines = ["Bobcat", "Excavator", "Backhoe", "Compactor"]

#this line wraps the whole program alows user to reset program
while True:
    
    #asks the operator to select which machine, corrects lowercase, and dose not let the operator enter random non-matching machines
    while True:
        #sets up the option to quit the program at any time
        print("\n(Enter 'Q' to Quit)")
        machine = input("Enter Machine: (Bobcat, Excavator, Backhoe, Compactor): ").title()
        if machine =='Q':
            print("\n**Closing Program**\n")
            sys.exit()
        if machine in valid_machines:
            break

        #this forces operator to slow down and give valid machine from list
        print(f"\n[!] Error: '{machine}' is not a recognized machine.")

    #shows the operator their givin machine then prompts for hours
    while True:
        try:
            hours_input = input(f"How many hours did {machine} run today? " )

        #float lets the operator use decimel points int would be a whole number
            hours = float(hours_input)

        #dose not let the operator enter a non-valid number 
            if 0 < hours <=24:
                break
            print("[!] Error: Hours must be between 0 and 24")

        #keeps the operator from entering text
        except ValueError:
            print("[!] Error: Enter a number")

    #the \n is like hitting enter and it adds a line break
    #the rest prints what the operator gave for inputs
    print(f"\n**--- VERIFY LOG ---**")
    print(f"Machine: {machine}")
    print(f"Hours:   {hours}")
    
    #to avoid the chance of the operator giving a wrong set of data the program asks for confirmation 
    confirm = input("Is this Correct (y/n)").lower()

    #if not already created creates ML directory then creates txt files for each machine and adds entries 
    if confirm =='y':
        today = datetime.date.today()
        log_folder = os.path.join(base_path, "machine_logs")
        os.makedirs(log_folder, exist_ok=True)
        full_path = os.path.join(log_folder, f"{machine}.txt")
        entry = f"{today} -- {hours} hours\n"

        #this opens the correct txt file and writes the entry "a" = append find and write or make new and write if needed
        with open(full_path, "a") as file:
            file.write(entry)

            #shows status of the entry as well as where it was saved
        print(f"**Entry Saved to {full_path}**")
        #+ "-"*30 is a cheat to have a visual linebreak without having to type - 30 times. so make a new line + 30 -'s
        print("\n**Ready for next entry**\n" + "-"*30)

    #gives instructions if they made a mistake and choose to re-enter data
    else: 
        print ("\n[!] Entry not saved: Enter new machine and or hours.")

    