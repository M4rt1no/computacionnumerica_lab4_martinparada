import csv
import os

def trapecio(t, h):
    v = t[0][1]
    for i in range(1, len(t)-1):
        v += 2*t[i][1]
    v += t[-1][1]
    return (t[0][1]+t[1][1])*h/2

def simpsonUnTerc(t, h):
    v = t[0][1]
    for i in range(1, len(t)-1):
        if i%2==1:
            v += 4*t[i][1]
        else:
            v += 2*t[i][1]
    v += t[-1][1]
    return v*h/3

def simpsonTresOct(t, h):
    return 3*h/8*(t[0][1]+3*(t[1][1]+t[2][1])+t[3][1])

def formulaGradoCuatro(t, h):
    return 2*h/45*(7*t[0][1]+32*t[1][1]+12*t[2][1]+32*t[3][1]+7*t[4][1])

def main():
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

    t = tabla[7:20]
    h = 86400/1000000

    r1 = 0
    for i in range(0, len(t)-1):
        r1+= trapecio(t[i:i+2], h)
    #Respuesta pregunta 1
    print("Volumen con regla del Trapecio:",r1)

    r2 = 0
    for i in range(0, len(t)-1, 2):
        r2+= simpsonUnTerc(t[i:i+3], h)
    #Respuesta pregunta 2
    print("Volumen con regla de Simpson 1/3:", round(r2, 6))

    r3 = 0
    for i in range(0, len(t)-1, 3):
        r3+= simpsonTresOct(t[i:i+4], h)
    #Respuesta pregunta 3
    print("Volumen con regla de Simpson 3/8:", round(r3, 6))

    r4 = 0
    for i in range(0, len(t)-1, 4):
        r4+= formulaGradoCuatro(t[i:i+5], h)
    #Respuesta pregunta 4
    print("Volumen con fórmula para n=4:",r4)

    r5 = r2 - 268.15*12*h
    #Respuestas pregunta 5
    print("Aumento de volumen del río:", r5)
    print("Aumento de volumen comparado con embalse Colbún", str(round(r5*100/1544, 6)) + "%")

if __name__ == "__main__":
    main()