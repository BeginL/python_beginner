def show():
    print(val + 1, end='')

val = 5
show()
print(val)

my_list = ['aaa', 'bbb', 'ccc']

def do(my_list):
    del my_list[1]
    my_list[1] = 'aaa'

do(my_list)
print(my_list)

def first(x):
    return x ** x

def second(x):
    return first(x) * first (x)

print(second(2))


def func(x, y):
    return x * x

print(func(2, 5))

def func(a):
    global b
    b = a + a
    return b

b = 10
print(func(13))
print(b)



def numerical():
    for i in range(10):
        yield i%2

for x in numerical():
    print(x, end='-')

user_input = int(input('What is your value? '))
print(1/user_input)
