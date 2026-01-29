from datetime import datetime

while True:
    print("\n---- Mess Cut Application ----")
    print("1. Apply Mess Cut")
    print("2.View Mess cuts")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "3":
        print("Thank you!")
        break

    elif choice== "1":
        email = input("Enter your email ID: ")

        if "@" not in email or "." not in email:
            print("Invalid email ID")
            continue

        start_date = input("Enter start date (DD-MM-YYYY): ")
        end_date = input("Enter end date (DD-MM-YYYY): ")

        try:
            start = datetime.strptime(start_date, "%d-%m-%Y")
            end = datetime.strptime(end_date, "%d-%m-%Y")
        except:
            print("Invalid date format! Use DD-MM-YYYY")
            continue

        if start > end:
            print("Start date cannot be after end date")
            continue

        file = open("messcut.txt", "a")
        file.write(email + "," + start_date + "," + end_date + "\n")
        file.close()

        print("Mess cut recorded successfully ✅")
    
    elif choice=="2":
        try:
            file=open("messcut.txt","r")
            lines=file.readlines()
            file.close()
            if len(lines)==0:
                print("No mess cut found!")
            else:
                print("All mess cuts....")
                for line in lines:
                    email,start,end=line.strip().split(",")
                    print("Email=",email)
                    print("From=",start)
                    print("To=",end)
                    print("-------")
        except:
            print("No mess cut File:")
    else:
        print("Invalid choice")           
