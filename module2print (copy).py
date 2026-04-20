len("Hello!")

print('Hello, World!')
print('Python speaking!')

print('Hello, World!', end='.')
print('Python speaking!')

first_name = 'John'
print('Your first name is', first_name, 'Welcome!', sep='-', end='=')

average_rating = input('Please provide your avg rating: ')
print(average_rating * 3)

a = int(input('First number: '))
b = int(input('Second number: '))
a = a % b
b = b % a
print(a, b)






x = 0
y = 1
a = x ^ y
b = x | y
c = x & y
print(a + b + c)