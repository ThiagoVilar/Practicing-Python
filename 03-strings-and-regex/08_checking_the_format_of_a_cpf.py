# Activity 08: Checking the format of a CPF
# Reads a CPF and checks if it is in the format XXX.XXX.XXX-XX,
# using a regular expression.

import re

cpf = input('Enter the CPF in the format XXX.XXX.XXX-XX: ')

if re.fullmatch(r'\d{3}\.\d{3}\.\d{3}-\d{2}', cpf):
    print('The CPF is in the correct format.')
else:
    print('The CPF is in the incorrect format.')