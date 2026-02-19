def asignarDatos():
  n=int(input("Profundidad del pozo(pulg)="))
  u=int(input("Energía(pulg/min)="))
  d = 1
  ascenso=0
  tiempo  = 0
  return n, u, d, ascenso, tiempo

def calculo(n, u, d, ascenso, tiempo):
  while True:
    ascenso += u #desplazamiento hacia arriba
    tiempo += 1  #Tiempo de ascenso
    if ascenso >= n:  #Si llegó a la cima sale del ciclo
      break;
    ascenso -= d #Desplazamiento hacia abajo
    tiempo += 1  #Tiempo de descanso
  return n, u, d, tiempo

def mostrarResultados(tiempo):
  print("Tiempo en salir:",tiempo)

def ejercicio_4():
    n, u, d, ascenso, tiempo=asignarDatos()
    n, u, d, tiempo=calculo(n, u, d, ascenso, tiempo)
    mostrarResultados(tiempo)