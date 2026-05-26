# logical operators are used to combine or modify comparison operations

# "and" operator- all sides of the statement must be true, else it resolves to false
age = 18
has_id = True

# TODO: use input to take in data. validate response for has_id to yes or no
if age>= 18 and has_id == True:
    print("Give access")
else: 
    print("No access!")


print("")
print("--------------------------------------------------------------------------")
print("")

# "or" operator- oly one side of the statement must be true for it to resolve as True

if age >= 18 or has_id == True:
    print("give access!")
else:
    print("No access!")


# "not" operator - negates the result of an operation
# reverses a condition
#print(not(5==5))
logged_in = True
if not logged_in:
    print("welcome back")
else:
    print("you're not a guest")

print("")
print("--------------------------------------------------------------------------")
print("")

#Disount eligibility
age = 65
is_student = False

if age >= 60 or is_student:
    print("Yay, discount applied!")
else:
    print("sorry, no discount for you! :")
