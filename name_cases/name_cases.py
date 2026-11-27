name = "Robyn"
print(f"Hello, {name}!")

print(f"Hello, {name.lower()}!")
print(f"Hello, {name.upper()}!")
print(f"Hello, {name.title()}!")
print(f"Hello, {name.capitalize()}!")
print(f"Hello, {name.swapcase()}!")

quote = f'A famous quote by {name} is: "Hello, {name}!"'
print(quote)

name2 = f"{name.center(20)} \n \t"
print(name2)
print(name2.lstrip())
print(name2.rstrip())
print(name2.strip())