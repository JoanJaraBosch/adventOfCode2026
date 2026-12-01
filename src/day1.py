import math

dictionary = {}
with open("input/day1.txt", "r", encoding="utf-8") as f:
    for linea in f:
        if int(linea) in dictionary:
            dictionary[int(linea)] += 1
        else:
            dictionary[int(linea)] = 1


def puzzle1():
    my_keys = sorted(dictionary, key=dictionary.get, reverse=True)[:3]
    producto = my_keys[0] * my_keys[1] * my_keys[2]
    print('The result of multiply the 3 most commons IDs is: ', producto)


def puzzle2():
    my_keys = sorted(dictionary, key=dictionary.get, reverse=False)[:3]
    producto = my_keys[0] * my_keys[1] * my_keys[2]
    print('The result of multiply the 3 least commons IDs is: ', producto)
