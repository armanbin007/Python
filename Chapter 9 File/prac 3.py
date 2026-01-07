def genTable(n1, n2):
    for i in range(n1, n2+1):
        f = open(f"table of {i}.txt", "a")
        for j in range(1, 11):
            f.write(f"{i} X {j} = {i*j}\n")
        f.close()

genTable(2, 20)