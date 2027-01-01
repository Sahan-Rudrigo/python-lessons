name = input("What is your name? ")
Birth_year = input("What year were you born? ")
City = input("What city do you live in? ")

Current_year = 2024
Age = Current_year - int(Birth_year)

print(f"+{'-'*32}+")
print(f"{'|your name : ' + name:<32}|")
print(f"{'|your age : ' + str(Age):<32}|") 
print(f"{'|your city : ' + City:<32}|")
print(f"+{'-'*32}+")