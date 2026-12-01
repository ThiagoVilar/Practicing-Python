# Activity 09: Finding words that start with a specific letter
# Reads a text and a starting letter and shows all the words
# of the text that start with that letter, using a regular expression.

import re

text = input('Enter the book title: ')
letter = input('Enter the starting letter for the search: ')

words = re.findall(rf'\b{letter}[a-zà-ÿ]*', text, re.IGNORECASE)

print(words)