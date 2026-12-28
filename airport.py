# if algorithm practice

name_of_client = str(input("Enter your name: "))


if name_of_client == "Tom" or name_of_client =="TOM" or name_of_client == "tom":
    print("Hello Tom, welcome to the airport.")
    surname_of_client = str(input("Please enter your surname: "))

    if surname_of_client == "Ford" or surname_of_client == "FORD" or surname_of_client == "ford":
        print("Hello Mr. Ford, welcome to the airport.")
        age_of_client = int(input("Please enter your age: "))
        
        if age_of_client == 65:
            print("Excellent, your flight to the London is leaving in 30 minutes, please proceed to the gate number 7.")
        
        else:
            default_client_destination = str(input("Please enter your destination: "))
        
            if default_client_destination == "Paris" or default_client_destination == "paris" or default_client_destination == "Paris":
                print("Your flight to Paris is leaving in 30 minutes, please proceed to the gate number 6.")
        
            else:
                print("Unfortunately, we do not have any flights to your destination at the moment. Please check back later.")

    else:
        print("Hello, welcome to the airport.")
        default_client_destination = str(input("Please enter your destination: "))

        if default_client_destination == "Paris" or default_client_destination == "paris" or default_client_destination == "Paris":
                print("Your flight to Paris is leaving in 30 minutes, please proceed to the gate number 6.")

        else:
             print("Unfortunately, we do not have any flights to your destination at the moment. Please check back later.")


else:
    print("Hello, welcome to the airport.")

normal_client_destination = str(input("Please enter your destination: "))

if normal_client_destination == "Paris" or normal_client_destination == "paris" or normal_client_destination == "Paris":
    print("Your flight to Paris is leaving in 30 minutes, please proceed to the gate number 6.")

else:
    print("Unfortunately, we do not have any flights to your destination at the moment. Please check back later.")