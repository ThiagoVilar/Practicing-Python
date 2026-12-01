# Activity 05: Finding numbers in a text
# Reads a prescription description and shows the number found in it,
# using a regular expression.

import re

prescription = input('Enter the prescription description: ')

number = re.search(r'\d+', prescription).group()

print(f'The prescription number is: {number}')