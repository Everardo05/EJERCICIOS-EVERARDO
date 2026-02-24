import math

class Ejercicio4():
    def __init__(self):
        self.A = 0
        self.B = 0
        self.C = 0
        self.D = 0
        self.mensaje = ""
        
    def leerDatos(self):
        self.A= int(input("a:  "))
        self.B = int(input("b:  "))
        self.C = int(input("c:  "))
        
    def calcularD(self):
        self.D=(self.B**2)-4*(self.A*self.C)
        if self.D>0:
            self.mensaje="La grafica es una hiperbola"
        else:
            if self.D==0:
                if self.A==0 and self.C==0:
                    self.mensaje="La grafica es una recta"      
                else:
                    self.mensaje="La grafica es una parabola"
            else:
                if self.D<0:
                    if self.A==self.C:
                        self.mensaje="La grafica es una circunferencia"
                else:
                    self.mensaje="La grafica es una elipse"
                    
    def mostrarResultados(self):
        print(self.mensaje)
                 
