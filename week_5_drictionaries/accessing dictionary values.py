from pprint import pprint
car = dict(
    brand = "ford",
    model = "mustang",
    engineLIters = 5.0,
    transmission = "manual",


)

# Or we can also create a dictionary using curly braces and key value pairs

car = {
    "brand": "ford",
    "model": "mustang",
    "engineLiters": 5.0,
    "transmission": "manual",
}

# You can access values in a dictionary using a source bracket and the nawme of the key as a string within

trans = car["transmission"]
print("car transmission is:",trans)



print("\n---------------------------------------------\n")

person = {
    "first_name": "favour",
    "last_name": "kemele",
    "age": 22,
    "pets": {"dog": "frieda", "cat": "sox"},
    "kids": ["victory", "ekele", "Godstime"],
}
pprint(person["kids"])

print("what  is the name of the 2nd child?")
secondchild = person["kids"][1]
print("the name of the 2nd child is:", secondchild)

print("\n---------------------------------------------\n")

print("what is the name of her dog?")
dog_name = person["pets"]["dog"]
print("the name of her dog is:", dog_name)


    