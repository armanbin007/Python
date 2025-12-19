lang = {}

for i in range(4):
    name = input("Enter friends name: ") # Same name then updates the previous value
    ln = input("Enter language name: ") # Allows same lang for different keys
    lang.update({name:ln})

print(lang)