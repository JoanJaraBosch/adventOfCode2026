from collections import Counter


orders = ['r', 'o', 'y', 'g', 'b', 'v']
with open("input/day2.txt", "r", encoding="utf-8") as f:
    program = f.read().strip()


def puzzle1():
    cont = 0
    for order in program:
        initial = 0
        while True:
            cont += 1
            aux = orders.pop(0)
            orders.append(aux)
            if order == orders[0]:
                break

    print('The robot moved: ', cont)


def puzzle2():
    counts = Counter(program)
    cont = 0

    for _ in range(len(program)):
        candidates = orders[1:] + orders[:1]

        for color in candidates:
            if counts[color] > 0:
                target = color
        counts[target] -= 1

        while True:
            cont += 1
            aux = orders.pop(0)
            orders.append(aux)
            if orders[0] == target:
                break

    print('The robot moved: ', cont)
