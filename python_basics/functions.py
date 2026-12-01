# A function is a block of code which only runs when it is called.
# In Python we use indentation instead of curly brackets.

# Create function
def sayHello(name='Sam'):
    print(f'Hello {name}')

# Return values
def getSum(num1, num2):
    total = num1 + num2
    return total

# A lambda is a small anonymous function, similar to a JS arrow function
getSumLambda = lambda num1, num2: num1 + num2

sayHello()
sayHello('Michael')
print(getSum(10, 3))
print(getSumLambda(10, 3))