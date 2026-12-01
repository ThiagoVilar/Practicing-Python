# Activity 05: Finding numbers in a text
# Reads a prescription description and shows the number found in it,
# using a regular expression.

import re

prescription = input('Enter the prescription description: ')

match = re.search(r'\d+', prescription)

if match is None:
    print('Your prescription does not contain a number.')
else:
    print(f'The prescription number is: {match.group()}')