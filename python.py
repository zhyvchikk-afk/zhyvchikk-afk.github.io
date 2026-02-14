# class Flight():
#     def __init__(self, capacity):
#         self.capacity = capacity
#         self.passenger = []

#     def add_passeneger(self, name):
#         if not self.open_seats():
#             return False
#         self.passenger.append(name)
#         return True

#     def open_seats(self):
#         return self.capacity - len(self.passenger)

# flight = Flight(3)

# people = ['Kostya', 'Oksana', 'Oleksandr', 'Eugene', 'Kristina']
# for person in people:
#     if flight.add_passeneger(person):
#         print(f"Added {person} to flight successfully")
#     else:
#         print(f'No available seats for {person}')

# def announce(f):
#     def wrapper():
#         print('About to run the function...')
#         f()
#         print('Done with the function.')
#     return wrapper

# @announce
# def hello():
#     print('Hello, World!')

# people = [
#     {"name": "Harry", "house": "Gryffindor"},
#     {"name": "Cho", "house": "Ravenclaw"},
#     {"name": "Draco", "house": "Slytherin"}
# ]

# people.sort(key=lambda person: person['name'])

# print(people)

import sys
try:
    x = int(input('x: '))
    y = int(input('y: '))
except ValueError:
    print('Error: Invalid input.')
    sys.exit(1)

try:
    result = x / y
except ZeroDivisionError:
    print('Error: Canot divide by 0.')
    sys.exit(1)



print(f'{x} / {y} = {result}')