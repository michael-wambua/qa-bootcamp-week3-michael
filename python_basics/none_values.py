# None is Python's null. It means "no value" and is falsy.

x = None

if not x:
    print('x is falsy!')

# None is falsy but NOT the same as False
print(None == False)    # False
print(x is None)        # True: the right way to check for None

# 0, '' and [] are also falsy, but they are not None
for value in [None, 0, '', [], False]:
    print(repr(value), 'is None:', value is None, '| falsy:', not value)

# None from a dictionary
person = {'name': 'Mario', 'age': 24}
gender = person.get('gender')         # None, no error
print(gender)

if gender is None:
    print('gender is missing')

# Default value instead of None
print(person.get('gender', 'not given'))

# A function with no return gives back None
def say_hi():
    print('hi')

result = say_hi()
print(result)                         # None