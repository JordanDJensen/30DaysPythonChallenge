# Day 4 exercise
# word1, word2, word3, word4 = "Thirty", "Days", "Of", "Python"
# space = " "
# sentence1 = word1 + space + word2 + space + word3 + space + word4

# print(sentence1)

# word_one, word_two, word_three = "Coding", "For", "All"
# sentence2 = word_one + space + word_two + space + word_three
# print(sentence2)

company = "Coding For All"
# print(company)

# print(len(company))
# print(company.upper())
# print(company.lower())

# print(company.capitalize())
# print(company.title())
# print(company.swapcase())
# new_company = company[7:14]
# print(new_company)

print(company.replace("Coding", "Python"))

phrase = "Python for Everyone"
print(phrase.replace("Everyone", "All"))

print(company.split(" "))
big_tech = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(big_tech.split(", "))

print(company[0])
print(len(company) - 1)
print(company[10])
p = phrase[0]
f = phrase[7]
e = phrase[11]
new_phrase = p + f + e
print(new_phrase)

c = company[0]
fore = company[7]
a = company[11]

new_company = c + fore + a

print(new_company)

print(company.find("C"))
print(company.find("F"))

company += " " + "People"
print(company.rfind("l"))

sentence3 = "You cannot end a sentence with because because because is a conjunction"

print(sentence3.find("because"))
print(sentence3.rfind("because"))


print(company.startswith("Coding"))
print(company.endswith("coding"))

# Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
# word1, word2, word3, word4 = "Thirty", "Days", "Of", "Python"
# space = " "
# sentence1 = word1 + space + word2 + space + word3 + space + word4

# print(sentence1)

# Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
# Declare a variable named company and assign it to an initial value "Coding For All".
# Print the variable company using print().
# Print the length of the company string using len() method and print().
# Change all the characters to uppercase letters using upper() method.
# Change all the characters to lowercase letters using lower() method.
# Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
# Cut(slice) out the first word of Coding For All string.
# Check if Coding For All string contains a word Coding using the method index, find or other methods.
# Replace the word coding in the string 'Coding For All' to Python.
# Change "Python for Everyone" to "Python for All" using the replace method or other methods.
# Split the string 'Coding For All' using space as the separator (split()) .
# "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
# What is the character at index 0 in the string Coding For All.
# What is the last index of the string Coding For All.
# What character is at index 10 in "Coding For All" string.
# Create an acronym or an abbreviation for the name 'Python For Everyone'.
# Create an acronym or an abbreviation for the name 'Coding For All'.
# Use index to determine the position of the first occurrence of C in Coding For All.
# Use index to determine the position of the first occurrence of F in Coding For All.
# Use rfind to determine the position of the last occurrence of l in Coding For All People.
# Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# Find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# Does 'Coding For All' start with a substring Coding?
# Does 'Coding For All' end with a substring coding?
# '   Coding For All      '  , remove the left and right trailing spaces in the given string.
# Which one of the following variables return True when we use the method isidentifier():
# 30DaysOfPython
# thirty_days_of_python
# The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
