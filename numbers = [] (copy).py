#numbers = []
#for i in range(1, 101):
    #numbers.append(i)
#print(numbers)

#numbers = [i for i in range(1, 101)]
#print(numbers)

#numbers = [i for i in range(1, 101) if i % 3 != 0]
#print(numbers)

#cells = [['A1', 'A2', 'A3'], ['B1', 'B2', 'B3']]
#for x in cells:
    #print('Element:', x)


#cells = [['A1', 'A2', 'A3'], ['B1', 'B2', 'B3']]
#for x in cells:
    #for y in x:
        #print('Element:', y)

#table = [['A1', 'A2', 'A3'], ['B1', 'B2', 'B3']]
#for row in table:
    #for cell in row:
        #print(cell, '', end='')
    #print()

#table = [[i for i in range(1, 6)] for j in range(4)]
#print(table)

list_us = ['New York City', 'Chicago']
list_uk = ['London', 'Bristol']
list_all = list_us + list_uk
print(list_all)

list_numbers = [0, 1] * 10
print(list_numbers)

fav_band = 'Green Day'
print(fav_band[6])

print(fav_band[:6])

text = 'please capitalize me'
text_cap = text.upper()
print(text_cap)

user_number = input('Please provide a number: ')
if user_number.isnumeric():
    print('Thank you, that\'s a correct number!')
else:
    print('Sorry,', user_number, 'is not a number!')

