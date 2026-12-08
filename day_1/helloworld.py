import math

# Day 1

print(2 + 3)  # addition
print(3 - 1)  # subtraction
print(2 * 3)  # multiplication
print(3 / 2)  # division
print(3**2)  # exponential
print(3 % 2)  # modulus
print(3 // 2)  # floor

# Check data types
print(type(10))
print(type(3.14))
print(type(1 + 3j))
print(type("Jordan"))
print(type([1, 2, 3]))
print(type({"name": "Jordan"}))
print(type({9.8, 3.14, 2.7}))
print(type((9.8, 3.14, 2.7)))

# Eculidean distance
point_one = (2, 3)
point_two = (10, 8)

distance = math.dist(point_one, point_two)
print(distance)
