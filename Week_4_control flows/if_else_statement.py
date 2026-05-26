light = "yellow"
#TODO: Take input and validate to ensure it's amongst allowed/ permitted colours

light = input("What colour is the traffic light?")
# allowed colors: red, yellow, green
if light == "red" or light == "yellow" or light == "green":

    # TODO: Modify colours into a list

    # one "equal to symbol" means assignment
    # double "equal to symbol" is for comparison

    # if-else statement
    # if condition:
    # code that runs if the condition is true

    if light == "green" or light == "blinking": #if clause
        print("Go")
    elif light == "yellow": #elif clause
        print("slow down")

    else: # Else clause
        print("Stop")

else: 
    
    print("Valid colors are red, green and yellow ONLY!")









    print("")
    print("-----------------------------------------------")
    print("")

temperature = 35
humidity = 15
# Read more truth table
if temperature > 30 or humidity < 20:
    print("warning: unusual weather condition detected")
else:
    print("weather conditions are normal")





