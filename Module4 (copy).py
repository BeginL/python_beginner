#top_cities = ['New York City', 'Los Angeles', 'Singapore', 'Chicago', 'Houston', 'Phoenix']
#del top_cities[2]
#print(top_cities)

#top_cities = ['New York City', 'Los Angeles', 'Singapore', 'Chicago', 'Houston', 'Phoenix']
#del top_cities[3:]
#print(top_cities)

#top_cities = ['New York City', 'Los Angeles', 'Singapore', 'Chicago', 'Houston', 'Phoenix']
#del top_cities[:]
#print(top_cities)

#top_cities = ['New York City', 'Los Angeles', 'Singapore', 'Chicago', 'Houston', 'Phoenix']
#del top_cities
#print(top_cities)


###new elements
#book_ratings = [7, 9, 5, 6, 8]
#book_ratings.append(4)
#print(book_ratings)

#book_ratings = [7, 9, 5, 6, 8]
#book_ratings.insert(1, 10)
#print(book_ratings)

#top_cities = ['New York City', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
#for city in top_cities:
    #print('Current city:', city)


top_cities = ['New York City', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
for city_index in range(len(top_cities)):
    print('Current index:', city_index, '| Current city:', top_cities[city_index], )


spendings = [32.45, 18.65, 23.45, 78.32, 5.23]
sum = 0.0
for spending in spendings:
    sum += spending
print('Money spent:', sum)


spendings = [1346.0, 987.50, 1734.40, 2567.0, 3271.45, 2500.0, 2130.0, 2510.30, 2987.34, 3120.50, 4069.78, 1000.0]
low = 0
normal = 0
high = 0
for spending in spendings:
    if spending < 1000.0:
        low += 1
    elif spending <= 2500.0:
        normal += 1
    else:
        high += 1
print('Numbers of months with low spendings: ' + str(low) + ', normal spendings: ' + str(normal) + ', high spendings: ' + str(high) + '.')


