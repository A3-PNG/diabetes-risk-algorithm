n = int(input("Enter number of readings: "))
total = 0

for i in range(1, n + 1):
    reading = int(input("Enter reading: "))
    total += reading

average = total / n

if average < 100:
    print("Low Risk")
elif average < 126:
    print("Medium Risk")
else:
    print("High Risk")

