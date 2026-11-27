
names = []

for i in range(5):
    name = input(f"Enter name {i + 1}: ")
    names.append(name)

print("\nOriginal names:", names)

names.reverse()

print("Reversed names:", names)
