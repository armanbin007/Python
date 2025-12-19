Arman = {  # Dictionary is a collection of keys-value pairs
    "name" : "Arman Bin Alauddin",
    "age" : 20,  # Can't have duplicate keys
    "phone" : "01631446587"
}
# print(Arman["name"])  # Accessing value using key
# print(Arman.items()) # returns tuples
# print(Arman.keys()) # returns keys
# print(Arman.values()) # returns values
# print(Arman.get("phone"))
Arman.update({"age": 21})  # updates the value of the key
print(Arman.get("age"))