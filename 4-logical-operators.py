# NOT operator
print(not True)


a = 1
print(not a == 1)
print(not a != 1)


# AND operator
is_verified = True
is_adult = True


print(is_verified and is_adult)


print(a < 4 and a > 0)


a = 0


print(a < 4 and a > 0)


# OR operator


is_adult = True
has_parent_signed_off = False
print(is_adult or has_parent_signed_off)


# Combine OR and AND


username = "admin"
password = "123"


print(username == "aldazar" and password == "1234" or username == "admin")


print((username == "aldazar" or username == "admin") and password == "1234")


# XOR operator
a = True
b = False

result = a ^ b
print(result)
