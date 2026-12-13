import csv
import os

def difCen(x, xi, fxi, h):
    f_sig = fxi[xi.index(x+h)]
    f_ant = fxi[xi.index(x-h)]
    return (f_sig - f_ant)/(2*h)









def main():
    tabla = []
    dirname = os.path.dirname(__file__)
    filename = os.path.join(dirname, '../data/lluvia_talca.csv')

    with open(filename, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            fila = []
            for elemento in row:
                try:
                    fila.append(int(elemento))
                except ValueError:
                    try:
                        fila.append(float(elemento))
                    except ValueError:
                        continue
            if fila:
                tabla.append(fila)
    
    tabla.remove([48])

    h = 3
    xi = []
    fxi = []
    for i in range(0, len(tabla)):
        xi.append(tabla[i][0])
        fxi.append(tabla[i][1])

    t = [6,18,30,54,78]
    r1 = [0]*len(t)

    for i in t:
        r1[t.index(i)] = round(difCen(i, xi, fxi, h), 5)

    #Respuestas pregunta 1
    print(t)
    print(r1)
    print("Momento de mayor intensidad: t =", t[r1.index(max(r1))])

    xi = [77, 78, 79]
    fxi = [141.5, 148.2, 148.7]
    h=1
    r2 = round(difCen(78, xi, fxi, h), 5)

    #Respuesta pregunta 2
    print("\nIntensidad en t=78 con h=1 :",r2)
    print(round(abs(r1[-1]-r2), 5))

    r3 = round(max(r1)*0.001*232000, 5)
    #Respuesta pregunta 3
    print("\nMetros cúbicos por hora caídos durante mayor intensidad:",r3,"\n")

    tabla = []
    dirname = os.path.dirname(__file__)
    filename = os.path.join(dirname, '../data/caudal_maule.csv')

    with open(filename, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            fila = []
            for elemento in row:
                try:
                    fila.append(int(elemento))
                except ValueError:
                    try:
                        fila.append(float(elemento))
                    except ValueError:
                        continue
            if fila:
                tabla.append(fila)

    xi = []
    fxi = []
    for i in range(0, len(tabla)):
        xi.append(tabla[i][0])
        fxi.append(tabla[i][1])

    t = [1, 2, 3, 4, 5, 6, 7]
    r4 = [0]*len(t)    
    for i in t:
        r4[t.index(i)] = round(difCen(i, xi, fxi, h), 5)

    #Respuestas pregunta 4
    print(t)
    print(r4)
    print("\nDía de mayor ascenso:", t[r4.index(max(r4))])
    print("Día de mayor descenso:", t[r4.index(min(r4))])
    for i in range(1, len(r4)-1):
        if r4[i]*r4[i+1]<0:
            print("Cambio de signo entre días", t[i],"y", t[i+1])

if __name__ == "__main__":
    main()