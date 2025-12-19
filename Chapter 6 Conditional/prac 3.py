p1 = "Make a lot of money"
p2 = "buy now"
p3 = "subscribe this"
p4 = "click this"


word = input("Enter your message: ")

if (p1 in word) or (p2 in word) or (p3 in word) or (p4 in word):
    print("This message is spam")
else:
    print("This message is not spam")