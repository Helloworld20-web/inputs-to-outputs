strinput = input("Please type a String: ")
strinput2 = input("Please type a second String: ")

halfstring = int(len(strinput) / 2)
halfstring2 = int(len(strinput2) / 2)

print(f"\nYour String is: {strinput}")
print(f"\nYour second String is: {strinput2}")

print(f"\nYour String after being multiplied five times is: {strinput*5}")

print(f"\nYour second String after being multiplied five times is: {strinput2*5}")

print(f"\nYour String after being reversed is: {strinput[::-1]}")

print(f"\nYour second String after being reversed is: {strinput2[::-1]}")

print(f"\nThe Length of your String is: {len(strinput)}")

print(f"\nThe Length of your second String is: {len(strinput2)}")

print(f"\nThe Half of your String is: {strinput[:halfstring]}")

print(f"\nThe Half of your second String is: {strinput2[:halfstring2]}")

print(f"\nYour two Strings combined is: {strinput + strinput2}")

print(f"\nYour two Strings combined and reversed is: {strinput[::-1] + strinput2[::-1]}")

print(f"\nYour two Strings combined and halved is: {strinput[:halfstring] + strinput2[:halfstring2]}")