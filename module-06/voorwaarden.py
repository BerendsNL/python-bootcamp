aantal = int(input("Aantal: "))
if aantal < 0:
    print("Ongeldig aantal")
elif aantal == 0:
    print("Uitverkocht")
elif aantal <4:
    print("Bijna op")
else:
    print("Op voorraad")        