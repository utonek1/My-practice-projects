# if algorithm practice

name_of_client = str(input("Enter your name: "))
print(" ") #To create a space between the input and the next line of code

if name_of_client == "Tom" or name_of_client =="TOM" or name_of_client == "tom":
    print("Hello Tom, welcome to the airport.")
    surname_of_client = str(input("Please enter your surname: "))
    print(" ") #To create a space between the input and the next line of code

    if surname_of_client == "Ford" or surname_of_client == "FORD" or surname_of_client == "ford":
        print("Hello Mr. Ford, welcome to the airport.")
        age_of_client = int(input("Please enter your age: "))
        print(" ") #To create a space between the input and the next line of code

        if age_of_client == 65:
            print("Excellent, your flight to the London is leaving in 30 minutes, please proceed to the gate number 7.")
            print(" ") #To create a space between the input and the next line of code
        
        else:
            default_client_destination = str(input("Please enter your destination: "))
            print(" ") #To create a space between the input and the next line of code
        
            if default_client_destination == "Paris" or default_client_destination == "paris" or default_client_destination == "Paris":
                print("Your flight to Paris is leaving in 30 minutes, please proceed to the gate number 6.")
                print(" ") #To create a space between the input and the next line of code
        
            else:
                print("Unfortunately, we do not have any flights to your destination at the moment. Please check back later.")
                print(" ") #To create a space between the input and the next line of code

    else:
        print("Hello, welcome to the airport.")
        default_client_destination = str(input("Please enter your destination: "))
        print(" ") #To create a space between the input and the next line of code

        if default_client_destination == "Paris" or default_client_destination == "paris" or default_client_destination == "Paris":
                print("Your flight to Paris is leaving in 30 minutes, please proceed to the gate number 6.")
                print(" ") #To create a space between the input and the next line of code

        else:
             print("Unfortunately, we do not have any flights to your destination at the moment. Please check back later.")
             print(" ") #To create a space between the input and the next line of code


else:
    print("Hello, welcome to the airport.")


    normal_client_destination = str(input("Please enter your destination: "))
    print(" ") #To create a space between the input and the next line of code

    if normal_client_destination == "Paris" or normal_client_destination == "paris" or normal_client_destination == "Paris":
        print("Your flight to Paris is leaving in 30 minutes, please proceed to the gate number 6.")
        print(" ") #To create a space between the input and the next line of code

    else:
        print("Unfortunately, we do not have any flights to your destination at the moment. Please check back later.")
        print(" ") #To create a space between the input and the next line of code
