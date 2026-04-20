emails = {
    'Lilita Biganina': 'lilijancika20@gmail.com',
    'Saulius Mantas Pruselaitis': 'saulius.mantas.pruselaitis@gmail.com',
    'Mice Apastalas': 'micesuodega@icloud.com'
}
print(emails['Saulius Mantas Pruselaitis'])

spanish_animals = {
    'dog': 'el perro',
    'cat': 'el gato',
    'horse': 'el caballo',
    'bird': 'el pajaro'
}
print(spanish_animals['bird'])

grades = {}
grades['John'] = 'A-'
grades['Anne'] = 'B'
print(grades)

if 'John' in grades:
    print('John got:', grades['John'])

del grades['John']
print(grades)

grades = {}
grades['John'] = 'A-'
grades['Anne'] = 'B'
for el in grades:
    print(el)
for el in grades.keys():
    print(el)
for el in grades.values():
    print(el)   

for person, grade in grades.items():
    print(person, 'got', grade)


sample_dict = {
    'mouth': 'Mund',
    'finger': 'Finger',
    'leg': 'Bein',
    'hand': 'Hand',
    'Face': 'Gesicht',
    'nose': 'Nase'
}

while True:
    user_input = input('Enter a word in English or EXIT: ')
    if user_input == 'EXIT':
        break
    if user_input in sample_dict:
        print('Translation:', sample_dict[user_input])
    else:
        print('No match!')

print('Bye!')
