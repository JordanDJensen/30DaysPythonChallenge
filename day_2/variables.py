import math

# Day 2: 30 Days of python programming
first_name = "Jordan"
last_name = "Jensen"
full_name = "Jordan Jensen"
country = "USA"
city = "SLC"
age = 31
year = 1994
is_married = True
is_true = False
is_light_on = True

spouse_fname, spouse_lname = "Cynthia", "Jensen Jijon"
print(
    first_name,
    last_name,
    full_name,
    country,
    city,
    age,
    year,
    is_married,
    is_true,
    is_light_on,
    spouse_fname,
    spouse_lname,
)

# Exercise 2
print(
    type(first_name),
    type(last_name),
    type(full_name),
    type(country),
    type(city),
    type(age),
    type(year),
    type(is_married),
    type(is_true),
    type(is_light_on),
    type(spouse_fname),
    type(spouse_lname),
)

print("Length:", len(first_name))
print("Length last name:", len(last_name))

num_one, num_two = 5, 4
total = num_one + num_two
diff = num_two - num_one
product = num_two * num_one
division = num_one / num_two
remainder = num_two % num_one
exp = num_two**num_one
floor_division = num_one // num_two
radius = 30
area_of_circle = math.pi * (30**2)
print(area_of_circle)
circum_of_circle = 2 * (math.pi * radius)
print(circum_of_circle)

new_radius = input("What is the radius of circle:")
new_area_of_circle = math.pi * (int(new_radius) ** 2)
print(new_area_of_circle)


f_name = input("What is your first name:")
l_name = input("What is your last name:")
new_country = input("What country are you from:")
new_age = input("What is your age:")

print(f_name)
print(l_name)
print(new_country)
print(new_age)
