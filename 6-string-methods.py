# My top 10 of most used string methods

fullname = "     John Doe     "

# lower
print(fullname.lower())

# upper
print(fullname.upper())

# strip
print(fullname.strip())

# index
print(fullname.index("o"))

# format
print("Hello {}".format(fullname))
print(f"Hello {fullname}")

# capitalize
title = "black friday discount 10%"
print(title.capitalize())

# join
letters = "hello"
print(" ".join(letters))
# split
message = "Hello, I am Bob"
print(message.split(" "))

# isalpha
message = "hello"
print(message.isalpha())

# isdigit
price = "10"
print(price.isdigit())