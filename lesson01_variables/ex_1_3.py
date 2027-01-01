#PART A
values = [42, 3.14, "42", True, None,"3.7"]

for v in values:
    print(f"{repr(v)} -> {type(v).__name__} ")
    

#PART B

number = 3.7

print(int(float(number)))  # Convert to float first, then to int
print(round(float(number)))  # Convert to float first, then round

#PART C

a = 5
b = 9

c = a
a= b
b= c

print(a,b)



