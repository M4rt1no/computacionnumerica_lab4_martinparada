import csv
import os


def DifDiv(xi,dd=[]):
    if len(xi) == 1:
        return xi[0][1]
    
    dd1 = DifDiv(xi[0:len(xi)-1])
    print("\n",dd1)
    dd2 = DifDiv(xi[1:len(xi)])
    print(dd1, dd2)
    print((dd2-dd1)/(xi[-1][0]-xi[0][0]),"\n")
    return (dd2-dd1)/(xi[-1][0]-xi[0][0])

def Newton(t, xi):
    resul = xi[0][1]
    for i in range(1, len(xi)):
        print(i, xi[0:i+1])
        aux = DifDiv(xi[0:i+1])
        for j in xi[0:i]:
            aux *= t-j[0]
        resul+=aux
    return resul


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

    t= 48
    xi= tabla[13:19]
    xi.remove([48])
    r1= Newton(t, xi)
    print(r1)
    
    xi.append(tabla[19])

if __name__ == "__main__":
    main()