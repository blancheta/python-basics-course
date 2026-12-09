# Convert to a String

# From a number (integer or float)
a = 1
result = str(a)
# print(result)
# print(type(result))

# From a boolean
a = True
result = str(a)
# print(result)
# print(type(result))

# Convert to a number

# From a string containing digits
a = "20"
result = int(a)
# print(result)
# print(type(result))

# From a string containing words (will fail)
a = "twenty"
# result = int(a)

# Convert to a Boolean

# From a string
a = "True"
result = bool(a)
# print(result)
# print(type(result))

a = "False"
result = bool(a)
# print(result)
# print(type(result))

# From a number or float
a = 2.0
result = bool(a)
# print(result)
# print(type(result))

a = 0
result = bool(a)
print(result)
print(type(result))

# Convert to a Float
a = True
result = float(a)
print(result)
print(type(result))