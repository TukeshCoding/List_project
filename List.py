x = ["apple", "grapes", "orange", "banana", "apple"]
# print(x)

x.append("lichi")
# print(x)

x.remove("apple")
print(x)

numbers = []

numbers.append(32)
numbers.append(65)
numbers.append(86)
numbers.append(43)

for item in numbers:
    print(item)

print("Largrst =", max(numbers))
print("Lowest =", min(numbers))
print("average =", sum(numbers)/len(numbers))