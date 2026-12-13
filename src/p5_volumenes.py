import csv
import os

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
    
    r1 = tabla[-1][1]*232000*0.001
    #Respuesta pregunta 1
    print("Volumen de agua caída:",r1)
    print("Volumen en piscinas olímpicas:", r1/2500)

    #Respuestas pregunta 2
    print("\nP(48) = 82.91")
    print("El 23:", round(82.91-tabla[8][1], 6))
    print("El 24:", tabla[24][1]-82.91)
    print("\nP(48) = 82.4")
    print("El 23:", round(82.4-tabla[8][1], 6))
    print("El 24:", tabla[24][1]-82.4)

    print("\nIntegral de la intensidad:", tabla[-1][1]-tabla[0][1])    

if __name__ == "__main__":
    main()