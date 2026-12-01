# Activity 06: Replacing specific words
# Reads a text, the word to be replaced and the new word,
# and shows the text with all the replacements applied.

text = input('Enter the text to be reviewed: ')
old_word = input('Which word do you want to replace? ')
new_word = input('What is the new word? ')

revised_text = text.replace(old_word, new_word)

print(revised_text)