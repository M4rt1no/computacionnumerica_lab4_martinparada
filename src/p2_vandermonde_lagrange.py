import csv
import os

def l(x, xi, k):
    resul = 1
    for i in range(0,len(xi)):
        if i != k:
            resul *= (x-xi[i][0])/(xi[k][0]-xi[i][0])
    return resul

def matrizV(xi):
    matriz_v = []
    b = []
    for i in range(0,len(xi)):
            fila = []
            for j in range(len(xi)-1, -1,-1):
                fila.append(xi[i][0]**j)
            matriz_v.append(fila)
            b.append(xi[i][1])
    return matriz_v, b

def PLagrange(x, xi):
    resul = 0
    for k in range(0, len(xi)):
        lk = l(x, xi, k)
        resul += xi[k][1] * lk
    return resul

def gauss(v, b):
    a = [0]*len(v)
    id = []
    for i in range(len(v)-1,-1,-1):
        id.append(i)
    for i in range(0, len(v)):
        for j in range(i, len(v)):
            if abs(v[j][i])>abs(v[i][i]):
                aux = v[i]
                v[i] = v[j]
                v[j] = aux
                aux = b[i]
                b[i]=b[j]
                b[j]=aux
                aux = id[i]
                id[i]=id[j]
                id[j]=aux

    for i in range(0, len(v)-1):
        for j in range(i+1, len(v)):
            if (v[j][i]!=0):
                pivote = v[j][i]
                for k in range(0, len(v[0])):
                    v[j][k] = v[j][k] - v[i][k]*pivote/v[i][i]
                b[j] = b[j] - b[i]*pivote/v[i][i]
    
    for i in range(len(a)-1, -1, -1):
        suma = 0
        for j in range(i, len(a)):
            suma += v[i][j]*a[j]
        a[i] = (b[i]-suma)/v[i][i]

    a_ordenado = [0]*len(a)
    for i in id:
        a_ordenado[i] = a[id.index(i)] 

    return a_ordenado

def PVandermonde(x, a):
    resul = 0
    for i in range(0, len(a)):
        resul+=a[i]*x**(len(a)-i-1)
    return resul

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

    x = 2.5
    xi = tabla[7:11]

    matriz_v,b = matrizV(xi)
    
    #Resultado pregunta 1
    a = gauss(matriz_v,b)

    #Resultados pregunta 2
    r1 = PVandermonde(x, a)
    r2 = PLagrange(x,xi)
    print("Resultado sistema de ecuaciones:",r1)
    print("Resultado polinomio de Lagrange:", r2)
    print("Diferencia entre resultados:", abs(r1-r2))

    der_a = []
    for i in range(0, len(a)-1):
        der_a.append(a[i]*(len(a)-i-1))

    #Resultados pregunta 3
    t1 = (-der_a[1] + (der_a[1]**2 -4*der_a[0]*der_a[2])**0.5)/(2*der_a[0])
    t2 = (-der_a[1] - (der_a[1]**2 -4*der_a[0]*der_a[2])**0.5)/(2*der_a[0])
    print("\nRaíces de P3'(t)=0 :", t1, "y", t2)

    if (t1 >= xi[0][0] and t1<=xi[-1][0]):
        peak = t1
    elif (t2 >= xi[0][0] and t2<=xi[-1][0]):
        peak = t2
    else:
        print("No se encontró raíz dentro de rango trabajado, primera raíz elegida.")
        peak = t1

    print("\nEl peak del caudal es en la raíz t =", peak)
    print("El caudal en su peak es:", PVandermonde(peak,a))
    print("\nDías desde t =", xi[0][0], ":", peak//1)
    print("Horas desde t =", xi[0][0], ":", round(peak%1*24))

    xi2 = xi[1:4]
    matriz_v,b = matrizV(xi2)
    a = gauss(matriz_v,b)
    der_a = []
    for i in range(0, len(a)-1):
        der_a.append(a[i]*(len(a)-i-1))

    t = -der_a[1]/der_a[0]
    #Resultados pregunta 4
    print("\nRaíz de P3'(t)=0 :", t)

    print("El peak del caudal es en la raíz t =", t)
    print("El caudal en su peak es:", PVandermonde(t,a))

    print("\nDías desde t =", xi[0][0], ":", t//1)
    print("Horas desde t =", xi[0][0], ":", round(t%1*24))

    print("\nEl resultado", peak, "es", end="")
    if peak >= xi[0][0] and peak<=xi[-1][0]:
        print(" interpolación.")
    else:
        print(" extrapolación.")

    print("El resultado", t, "es", end="")
    if t >= xi2[0][0] and t<=xi2[-1][0]:
        print(" interpolación.")
    else:
        print(" extrapolación.")


if __name__ == "__main__":
    main()