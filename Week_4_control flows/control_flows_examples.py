print("")
print("========================================")
print("password lenghth check")
print("=============================================")
print("")

password = input ("Enter a password:")

# Rules:
# At least one uppercase letter
# At least one lowercase letter
# At least one special character
# 8 characters minimum

min_lenght = len(password) >= 8
has_uppercase = password.lower() != password
has_lowercase = password.upper()!= password
print("Has ~ 8 characters", min_lenght)
print("Has uppercase", has_uppercase)
print("Has lowercase", has_lowercase)

if min_lenght and has_uppercase and has_lowercase:
    print("Welcome to Dev & Design!")
else:
    print("Your passwod is not secure enough!")
    print("")


print("========================================")
print("Grade classification")
print("=============================================")
print("")

# Take a sore and convert to a grade letter, ranging from A to F
# Where A is for scores between 85 and 100
# B is for scores between 70 and 85
# C is for scores between 55 and 70
# D is for scores between 45 and 55
# E is for scores between 30 and 45
# F is for scores below 30 (0 and 30)

score = input("Enter your score(o to 100):")

if score.isnumeric():
   score = int(score)
   #Todo writwe a check for when score is above 100
    if score >= 85 and score <= 100:
      print("Grade is A")
    elif score >= 70 and score < 85:
       print("Grade is B")
    elif score >= 55 and score < 70:
       print("Grade is C")
    elif score >= 45 and score < 55:
       print("Grade is D")
    elif score >= 30 and score < 45:
       print("Grade is E")
    elif score >= 0 and score < 30:
       print("Grade is F")
    else:
      print("Please enter a valid number between 0 and 100")
       
    
    



else:

    print("Please enter a valid number between 0 and 100")
    


