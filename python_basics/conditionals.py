x = 10
y = 5

# Basic if / elif / else
if x > y:
    print(f'{x} is greater than {y}')
elif x == y:
    print(f'{x} is equal to {y}')
else:
    print(f'{x} is less than {y}')

# Nested if
if x > 2:
    if x <= 10:
        print(f'{x} is greater than 2 and less than or equal to 10')

# Logical operators: and, or, not (not &&, ||, !)
if x > 2 and x <= 10:
    print(f'{x} is greater than 2 and less than or equal to 10')

if x > 2 or x <= 10:
    print('At least one condition is true')

if not x == 5:
    print('x is not 5')

# Membership: in, not in
numbers = [1, 2, 3, 4, 5]
if x in numbers:
    print(f'{x} is in the list')
if x not in numbers:
    print(f'{x} is not in the list')

# Identity: is, is not (use these for None)
if x is not None:
    print('x has a value')