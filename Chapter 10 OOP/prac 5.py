from random import randint
class Train:
    seats = randint(5, 15)
    fare = randint(250, 550)

    def book(x):
        no = int(input("Number of tickets to book: "))
        x.seats -= no
        frm = input("From: ")
        to = input("To: ")
        print(f"{no} tickets have been booked!\nFrom {frm} to {to}")

    def getStatus(x):
        print("\nFare for a ticket:", x.fare)
        print("Seats available:", x.seats)

L = Train()
L.book()

L.getStatus()