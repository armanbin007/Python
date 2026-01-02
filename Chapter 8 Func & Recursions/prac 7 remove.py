def rmF(x, word):
    n = []
    for item in x:
        if not(item == word):
            n.append(item.strip(word))
    return n   
l = ["fuchka", "harryka", "kaami", "ka"]

print(rmF(l, "ka"))