guess = int(input('When was Python 1.0 released? '))
while guess != 1994:
    if guess > 1994:
        print('It was earlier than that! ')
    else:
        print('It was later than that! ')

        guess = int(input('When was Python 1.0 released? '))
print('Correct!')

