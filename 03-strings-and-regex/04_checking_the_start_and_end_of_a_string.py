# Activity 04: Checking the start and end of a string
# Reads a URL and checks if it starts with "https://" and ends with ".com".
# Shows whether the URL is valid or invalid.

url = input('Enter the URL for validation: ')

if url.startswith('https://') and url.endswith('.com'):
    print('Valid URL!')
else:
    print('Invalid URL!')