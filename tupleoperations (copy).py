user_data = ('John', 'American', 1964)
print(len(user_data))

user_data = ('John', 'American', 1964)
if 'American' in user_data:
    print('This person comes from the US!')

user_data = ('John', 'American', 1964)
for element in user_data:
    print(element)

user_data = ('John', 'American', 1964) + ('teacher', 'male')
print(user_data)

numbers = (0, 1) * 10
print(numbers)

#for capital in capital:
    #print('Name:', capital[0], ', Country:', capital[1], ', Population:', capital[2])


connections = [
('Amsterdam', 'Dublin', 100),
('Amsterdam', 'Rome', 140),
('Rome', 'Warsaw', 130),
('Minsk', 'Prague', 95),
('Stockholm', 'Rome', 190),
('Copenhagen', 'Paris', 120),
('Madrid', 'Rome', 135),
('Lisbon', 'Rome', 170),
('Dublin', 'Rome', 170)
]

counter = 0
sum = 0.0

for con in connections:
    if con[1] == 'Rome':
        counter += 1
        sum += con[2]

print(counter, 'connections lead to Rome with an average flight time of', sum/counter, 'minutes')