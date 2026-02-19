def asignarDatos():
  password = "lunes"
  intentos = 0
  palabra = ""
  return(palabra, password, intentos)

def validacion(palabra, password, intentos):
  while palabra != password:
    palabra = input("Contraseña:")
    intentos += 1
    if intentos == 5:
      print("Excediste las oportunidades")
      break

def ejercicio_2():
    palabra, password,intentos = asignarDatos()
    validacion(palabra, password, intentos)