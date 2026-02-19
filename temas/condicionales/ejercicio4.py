#Lectura de datos
def LeerDatos():
  A= int(input("A=  "))
  B= int(input("B=  "))
  C= int(input("C=  "))
  return (A,B,C)

def AnalizarDatos(A,B,C):
  d=B**2-4*A*C
  if d>0:
    msj="La figura es una Hiperbola"
  if d==0:
    if A==0 and C==0:
      msj="La figura es una recta"
    else:
      msj="La figura es una parabola"
  if d<0:
    if A==C:
      msj="La figura es una circunferencia"
    else:
      msj="La figura es una elipse"
  return msj

def mostrarMensaje(msj):
  print(msj)

def ejercicio_4():
    A,B,C = LeerDatos()
    msj=AnalizarDatos(A,B,C)
    mostrarMensaje(msj)
    