"""
**********************************
CS 1026A Fall 2025
Assignment 1: Gas Station
Created By: Winnie Zhang
Student ID: zzha2456
Student Number: 251508584
File Created: September 26, 2025
**********************************
This file is used to calculate the gas price for different types of fuels based on users fuel type input.
Upon meeting an error, specific error messages will be displayed for the user.
Once all inputs are correctly processed, the program will output the price of the gas given the user's information.
"""

# GLOBAL VARIABLES
litre_of_fuel = ""
regular = 1.42
extra = 1.53
premium = 1.60
diesel = 1.75

# Takes user input for the type of fuel.
fuel_type = input("Enter your fuel type [regular, extra, premium, diesel]: ").strip().lower()
"""
I will make comments on the first nested if statement as the code repeats for each fuel type. 
"""
# conditional statement for "regular" fuel type.
if fuel_type == "regular":
    litre_of_fuel = input("How many litres of fuel do you need?: ")
    # checks if the input contains a decimal point or not.
    if "." not in litre_of_fuel:
        print("invalid number. please enter a floating point number.")
    # checks if the input has decimals after the whole number.
    elif litre_of_fuel.endswith("."):
        print("invalid number. your input should have decimals.")
    # checks if the input starts with a decimal point.
    elif litre_of_fuel.startswith("."):
        print("invalid number. your input should start with a number.")
    # checks if the input has more than 1 decimal point input.
    elif litre_of_fuel.count(".") > 1:
        print("invalid number")
    # removes the decimal from the input and checks if the rest are digits.
    # if true, the input would be a decimal WITH the period.
    # not statement negates the statements and turns it into an error proof statement.
    elif not litre_of_fuel.replace(".", "", 1).isdigit():
        print("invalid number. input may only contain numbers.")
    else:
        # converts input into float once above cases are satisfied.
        litre_of_fuel = float(litre_of_fuel)
        if litre_of_fuel <= 0.0:
            print("invalid number. input must be greater than 0.")
        else: # takes user input and multiples by the price per litre.
            litre_of_fuel = litre_of_fuel * regular
            cost_formatted = f"${litre_of_fuel:,.2f}" # formatting the cost to two decimal places.
            print("Cost:", cost_formatted)

# conditional statement for "extra" fuel type.
elif fuel_type == "extra":
    litre_of_fuel = input("How many litres of fuel do you need?: ")
    if "." not in litre_of_fuel:
        print("invalid number. please enter a floating point number.")
    elif litre_of_fuel.endswith("."):
        print("invalid number. your input should have decimals.")
    elif litre_of_fuel.startswith("."):
        print("invalid number. your input should start with a number.")
    elif litre_of_fuel.count(".") > 1:
        print("invalid number")
    elif not litre_of_fuel.replace(".", "", 1).isdigit():
        print("invalid number. input may only contain numbers.")
    else:
        litre_of_fuel = float(litre_of_fuel)
        if litre_of_fuel <= 0.0:
            print("invalid number. input must be greater than 0.")
        else:
            litre_of_fuel = litre_of_fuel * extra
            cost_formatted = f"${litre_of_fuel:,.2f}"
            print("Cost:", cost_formatted)

# conditional statement for "premium" fuel type.
elif fuel_type == "premium":
    litre_of_fuel = input("How many litres of fuel do you need?: ")
    if "." not in litre_of_fuel:
        print("invalid number. please enter a floating point number.")
    elif litre_of_fuel.endswith("."):
        print("invalid number. your input should have decimals.")
    elif litre_of_fuel.startswith("."):
        print("invalid number. your input should start with a number.")
    elif litre_of_fuel.count(".") > 1:
        print("invalid number")
    elif not litre_of_fuel.replace(".", "", 1).isdigit():
        print("invalid number. input may only contain numbers.")
    else:
        litre_of_fuel = float(litre_of_fuel)
        if litre_of_fuel <= 0.0:
            print("invalid number. input must be greater than 0.")
        else:
            litre_of_fuel = litre_of_fuel * premium
            cost_formatted = f"${litre_of_fuel:,.2f}"
            print("Cost:", cost_formatted)

# conditional statement for "diesel" fuel type.
elif fuel_type == "diesel":
    litre_of_fuel = input("How many litres of fuel do you need?: ")
    if "." not in litre_of_fuel:
        print("invalid number. please enter a floating point number.")
    elif litre_of_fuel.endswith("."):
        print("invalid number. your input should have decimals.")
    elif litre_of_fuel.startswith("."):
        print("invalid number. your input should start with a number.")
    elif litre_of_fuel.count(".") > 1:
        print("invalid number")
    elif not litre_of_fuel.replace(".", "", 1).isdigit():
        print("invalid number. input may only contain numbers.")
    else:
        litre_of_fuel = float(litre_of_fuel)
        if litre_of_fuel <= 0.0:
            print("invalid number. input must be greater than 0.")
        else:
            litre_of_fuel = litre_of_fuel * diesel
            cost_formatted = f"${litre_of_fuel:,.2f}"
            print("Cost:", cost_formatted)

else: # Fuel type is not one of the four options, therefore code is terminated.
    print("invalid fuel type")
    