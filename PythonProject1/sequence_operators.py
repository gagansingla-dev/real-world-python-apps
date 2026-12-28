string1 = "he's"
string2 = "probably "
string3 = "pining "
string4 = "for the "
string5 = "fjords "

print(string1 + string2 + string3 + string4 + string5)
print("he's " "probably " "pining " "for the " "fjords")

# automatically concatenates adjacent string literals
test_string = "Gagan"                                   " Singla"
print(test_string)

# default separator is space
print("Hello", "World", 123)

# string multiplication
print("Hello " * 5)

print("Hello " * 5 + str(4))

today = "friday"
print("day" in "today")     # True
print("fri" in "today")     # True
print("thur" in "today")    # True