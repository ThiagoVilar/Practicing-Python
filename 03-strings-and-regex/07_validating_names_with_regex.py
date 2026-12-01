# Activity 07: Validating names with regex
# Reads a customer name and checks if it starts with an uppercase letter
# and contains only letters, using a regular expression.

import re

name = input('Enter the customer name for validation: ')

if re.fullmatch(r'[A-Z][a-z]*', name):
    print('Valid name!')
else:
    print('Invalid name!')