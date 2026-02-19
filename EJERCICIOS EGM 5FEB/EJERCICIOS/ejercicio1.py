import math

def LeerDatos():
  x = float(input("x="))
  tolerancia = float(input("Tolerancia="))
  valorReal = math.sin(x)
  return x, tolerancia, valorReal 

def calcularX(x, tolerancia, valorReal):
  k = 0
  aprox = 0
  while True:
    aprox += ((-1)**k*x**(2*k+1))/math.factorial(2*k+1)
    k += 1
    error = math.fabs((valorReal - aprox)/valorReal) * 100
    if error < tolerancia:
      break
  return aprox, error

def mostrarResultados(valorReal, aprox, error):
  print("Valor real = ", valorReal)
  print("Aproximación = ", aprox)
  print("Error = ",error)

def ejercicio_1():
    x, tolerancia, valorReal=LeerDatos()
    aprox, error=calcularX(x, tolerancia, valorReal)
    mostrarResultados(valorReal, aprox, error)