# Pregunta 1

## Apartado 1

Fórmulas:
> Diferencias divididas
> orden 0: f[x_k] = f(x_k)
> orden 1: f[x_k, x_k+1] = f[x_k+1] − f[x_k] / x_k+1 − x_k
> orden i: f[x_k, ..., x_k+i] = f[x_k+1, ..., x_k+i] − f[x_k, ..., x_k+i−1]/x_k+i − x_k

## Apartado 2

## Apartado 3

## Apartado 4

# Pregunta 2

## Apartado 1

## Apartado 2

## Apartado 3

## Apartado 4

# Pregunta 3

## Apartado 1

## Apartado 2

## Apartado 3

## Apartado 4

# Pregunta 4

## Apartado 1

## Apartado 2

## Apartado 3

## Apartado 4

## Apartado 5

# Pregunta 5

## Apartado 1

> Volumen V[m^3] = mm * 0,001 * m^2

> Piscinas = V / 2500[m^3]

Volumen de agua: 36145,6 [m^3]

Volumen en piscinas: 14,45824

## Apartado 2

> Volumen V[m^3] = mm * 0,001 * m^2

Con valor calculado (82,91[mm]):
28,31 el 23. 31,89 el 24.

Con valor real (82,4[mm]):
27,8 el 23. 32,4 el 24.

Hubo diferencia en cada día de 0,51[mm]

## Apartado 3



## Apartado 4

# Tablas

## Pregunta 1: Diferencias divididas

| k | x_k | f(x_k) | dd1 | dd2 | dd3 | dd4 |
| --------- | --------- | --------- | --------- | --------- | --------- | --------- |
| 0 | 39 | 74,4 | 0,9 | -0,077778 | 0,021296 | -0,002387 | 
| 1 | 42 | 77,1 | 0,433333 | 0,177778 | -0,014506 |  | 
| 2 | 45 | 78,4 | 2,033333 | 0,003704 |  |  |
| 3 | 51 | 90,6 | 2,066667 |  |  |  |
| 4 | 54 | 96,8 |  |  |  |  |

## Pregunta 2: Diferenciación numérica lluvia

| t[h] | 6 | 18 | 30 | 54 | 78 |
| --------- | --------- | --------- | --------- | --------- | --------- |
| P'(t)[mm/h] | 3,7 | 2,71667 | 2,48333 | 1,93333 | 4,5 |

## Diferenciación numérica caudal 

| t[días] | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --------- | --------- | --------- | --------- | --------- | --------- | --------- | --------- |
| Q'(t)[(m^3/s)/día] | 2204,39 | 884,225 | -975,47 | -1398,245 | -775,15 | -377,935 | -261,36 |

# Prompts utilizados

No se utilizó IA.

## Fuentes de información utilizadas:
* [Getting Started with Markdown](https://doi.org/10.46430/phen0046)
* [csv library](https://docs.python.org/3.15/library/csv.html)
* [Relative paths in Python](https://stackoverflow.com/a/918178)
* [Fórmula para n=4](https://es.wikipedia.org/wiki/Fórmulas_de_Newton-Cotes)
* Material del aula virtual