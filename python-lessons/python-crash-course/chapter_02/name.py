name = 'ada lovelace'

print(name.title())
print(name.upper())
print(name.lower())

first_name = 'Ada'
last_name = 'Lovelace'
full_name = f'{first_name} {last_name}'

print(full_name)

print(f'Hello, {full_name.title()}')

message = f'Hello, {full_name.title()}!'
print(message)

print('adding a tab to a string: \tPython')

print('Adding a new line \n to a phrase')

print('My favorite programming languages are: \n \t Python \n \t\t C \n \t\t\t C++')

message = '    Python    '
print(message)
print(message.rstrip())
print(message.lstrip())
print(message.strip())

# removing prefixes
url = 'https://google.com'
print(url.removeprefix('https://'))
print(url.removesuffix('.com'))
