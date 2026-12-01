# A dictionary is a collection which is unordered, changeable and indexed. No duplicate members.

# Create dict
person = {
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30
}

# Use constructor
person2 = dict(first_name='Sara', last_name='Williams')

# Get value
print(person['first_name'])
print(person2['last_name'])

# .get returns a default instead of an error
print(person.get('email', 'no email'))
print(person.get('email'))   # None