with open("input/day3.txt") as f:
    mapa = [list(linea.rstrip("\n")) for linea in f]


def search_squares(i, j, mapa):
    cont = 0
    inici_j = j
    list_coordenades = []
    if mapa[i][j] == '#' and j < len(mapa[i]):
        j += 1
        while j < len(mapa[i]):
            if mapa[i][j] == '#':
                list_coordenades.append(j)
            j += 1
        if len(list_coordenades) > 0:
            for coordenada in list_coordenades:
                suma = abs(inici_j-coordenada)
                if suma+i < len(mapa) and suma+inici_j < len(mapa[i]):
                    if mapa[i+suma][inici_j] == '#' and mapa[i+suma][coordenada] == '#':
                        cont += 1
        else:
            return 0
    else:
        return 0
    return cont


def search_paralelogram(i, j, mapa):
    cont = 0
    inici_j = j
    list_coordenades = []
    if mapa[i][j] == '#' and j < len(mapa[i]):
        j += 1
        while j < len(mapa[i]):
            if mapa[i][j] == '#':
                list_coordenades.append(j)
            j += 1
        if len(list_coordenades) > 0:
            for coordenada in list_coordenades:
                i += 1
                while i < len(mapa):
                    if mapa[i][inici_j] == '#' and mapa[i][coordenada] == '#':
                        cont += 1
                    i += 1
        else:
            return 0
    else:
        return 0
    return cont


def puzzle1():
    cont = 0
    i = 0
    while i < len(mapa):
        j = 0
        while j < len(mapa[i]):
            cont += search_squares(i, j, mapa)
            j += 1
        i += 1
    print('The are: ', cont, 'squares')


def puzzle2_aux():
    cont = 0
    i = 0
    while i < len(mapa):
        j = 0
        while j < len(mapa[i]):
            # codi per trobar paralelograms
            cont += search_paralelogram(i, j, mapa)
            j += 1
        i += 1
    print('The are: ', cont, 'paralelograms')


def puzzle2():
    t={x+y*1j for y,r in enumerate(open("input/day3.txt")) for x,c in enumerate(r) if c=="#"}
    p=q=0
    for a in t:
     for b in t:
      if (d:=b-a).real>0 and d.imag>=0 and a+(v:=d*1j) in t and b+v in t:p+=d.imag==0;q+=1
    print('The are: ', q, 'paralelograms')
