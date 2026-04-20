def greet():
    print('Hello, my dear!')

greet()


input_numbers = [5.0, 3.5, 7.8, 9.9, 10.0]

sum = 0.0
for number in input_numbers:
    sum += number
average = sum / len(input_numbers)

print(average)


def get_average(input_numbers):
    sum = 0.0
    for number in input_numbers:
        sum += number
    average = sum / len(input_numbers)
    print(average)

get_average([5.0, 3.5, 7.8, 9.9, 10.0])


def print_letter_count(text, letter):
    counter = 0
    for char in text:
        if char == letter:
            counter += 1
    print('Number of', letter, 'is', counter)
print_letter_count('Welcome', 'e')
print_letter_count('People say nothing is impossible, but I do nothing every day.', 'a')
print_letter_count('e', 'Welcome')
print_letter_count(text='Welcome', letter='e')
print_letter_count(letter='e', text='Welcome')

print('Hello', 'How are you?', end='.', sep='-')

def print_letter_count(text='This is the default string to search', letter='a'):
    counter = 0
    for char in text:
        if char == letter:
            counter += 1
    print('Number of', letter, 'is', counter)
print_letter_count('How many letters a are here?')
print_letter_count()
print_letter_count('Search here', letter='a')

def show_truth():
    global mysterious_var 
    mysterious_var = 'New Surprise!'
    print(mysterious_var)

mysterious_var = 'Surprise!'
print(mysterious_var)
show_truth()
print(mysterious_var)



def show_truth():
    mysterious_var.append('New Surprise!')
    print(mysterious_var)

mysterious_var = ['Surprise!']
print(mysterious_var)
show_truth()
print(mysterious_var)


#number = input('what is number?')

print_return = print('Hello world!')
print(print_return)

x = None
if x:
    print('None is True')
elif x is False:
    print ('None is False')
else:
    print('None is not True, or False, None is just None')

x = None
if x is None:
    print('yes')
if x == None:
    print('it does')

def greet():
    print('Hello!')
x = greet()
print(x)

def get_average(input_numbers):
    sum = 0.0
    for number in input_numbers:
        sum += number
    average = sum / len(input_numbers)
    return average
print('The average is:', get_average([5.0, 3.5, 7.8, 9.9, 10.0]))

average = get_average([5.0, 3.5, 7.8, 9.9, 10.0])
if average > 5.0:
    print('The average is too high!')


def get_average(input_numbers):
    sum = 0.0
    for number in input_numbers:
        sum += number
    average = sum / len(input_numbers)
    return average
    print('Show me!')

print(get_average([2]))

def is_first_last_equal (number_list):
    if len(number_list) == 0:
        return
    if (number_list[0] == number_list[-1]):
        return True
    else:
        return False
print(is_first_last_equal([10, 20, 30, 40, 10]))
print(is_first_last_equal([10, 20, 30, 40, 50]))
print(is_first_last_equal ([]))

def unique(input_list=[]):
    to_return = []
    for el in input_list:
        if el not in to_return:
            to_return.append(el)
    return to_return
print(unique([1, 1, 4, 5, 1]))
print(unique(['Mark','Mark','John','Anne']))