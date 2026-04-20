i = 0 
#while i <= 10:
    #i += 1
    #if i % 2 == 0:
        #break
    #print('*')


x = 1
x = x == x

#a = 5
#b = 1
#c = a > b or b < a and a ==1
#print(c)

#choice = int(input('Pick a number: '))
#if choice == 3:
    #print('Good choice')
#else:
    #print('You could have chosen better')
#else:
    #print('No luck this time')


answer_a = int(input('Try to guess the first number: '))

if answer_a == 8:
    answer_b = int(input('Correct! Now, guess the second number: '))
    if answer_b == 5:
        print('You won!')
    else:
        print('You only got one number right. So close!')
else:
    print('Wrong!')


#counter = 1
#while counter < 11:
    #print(counter)


#for x in 'i am having fun today':
    #print(x)


#for i in range(1, 12):
    #if i % 4 == 0:
        #continue
    #print(i, end='-')


i = 1
while i < 5:
    print(i, end=' ')
    i += 1
else:
    print(i, end=' ')


for a in range(1, 6):
    for b in range(1, 10):
        if(a == b):
            print(a)