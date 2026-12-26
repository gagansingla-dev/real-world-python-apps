

parrot = "Norwegian Blue"

print(parrot[-4:-2])
print(parrot[-4:12])


print(parrot[0:6:2])

print(parrot[::])

number = "9,223;372:854 775"

separators = number[1::4]

print(separators)

values = "".join(char if char not in separators else " " for char in number).split()
print([int(val) for val in values])