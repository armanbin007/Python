keyword = "Harry"

text = input("Enter post: ")
if keyword.lower() in text.lower():
    print("Post is about Harry")
else:
    print("Post isn't about Harry")