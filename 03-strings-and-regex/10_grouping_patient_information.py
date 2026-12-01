# Activity 10: Grouping patient information
# Reads a patient's full name and birth year in the format
# "FirstName LastName - Year" and shows each part separately,
# using regex capture groups.

import re

data = input('Enter the full name and the birth year of the patient: ')
pattern = r'(\w+) (\w+) - (\d{4})'

result = re.search(pattern, data)

if result:
    first_name = result.group(1)
    last_name = result.group(2)
    birth_year = result.group(3)

    print(f'First Name: {first_name}')
    print(f'Last Name: {last_name}')
    print(f'Birth Year: {birth_year}')
else:
    print('Invalid format!')