def get_factorial(number):
    factorial = 1
    for x in range(1, number + 1):
        factorial *= x
    return factorial
print(get_factorial(6))


def get_factorial_recursive(number):
    if number <= 1:
        return 1
    return number * get_factorial_recursive(number - 1)
print(get_factorial_recursive(6))


def get_number():
    for i in range(1, 4):
        yield i
generator = get_number()
print(next(generator))
print(next(generator))
print(next(generator))

#for x in get_number():
    #print(x)

#numbers = list(get_number())
#print(numbers)

try:
    value = int(input('Enter an integer: '))
    print('The inverse of', value, 'is', 1/value)
except ValueError:
    print('You did not provide a number, so I will not calculate the inverse')
except ZeroDivisionError:
    print('You provided 0 and division by 0 is not possible, sorry')
except:
    print('Something strange happened here, sorry')


