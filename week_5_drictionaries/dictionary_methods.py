# get () method

print("========================================")
print("get() method")---- Used to retrieve a dictionary item using the key name
print("=============================================")
print("")
person = {
    "first_name": "favour",
    "last_name": "kemele",
    "age": 22,
    "pets": {"dog": "frieda", "cat": "sox"},
    "kids": ["victory", "ekele", "Godstime"],
}


print("\n---------------------------------------------\n")


print("Frirst Name(with get() method):", person.get("first_name"))
print("First Name (without method):", person["first_name"])


 print("\n")
print("========================================")
print("clear() method"----delete the dictionary content
print("=============================================")
print("")

person_b = {
    "first_name": "favour",
    "last_name": "kemele",
    "age": 22,
    "pets": {"dog": "frieda", "cat": "sox"},
    "kids": ["victory", "ekele", "Godstime"],

 
 person_b.clear()
 pprinnt(person_b)
rint("========================================")
print("copy()----creates a shalllow/mirror copy of a dictionary")   
print("=============================================")
print("")

person_a = person.copy()
pprint(person_a)
