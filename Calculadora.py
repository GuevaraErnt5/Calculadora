import tkinter as tk
from tkinter import messagebox


#CALCULADORA 
class Calculadora:

    def calcular(self, *args):
     
        if len(args) == 2 and all(isinstance(x, int) for x in args):
            return args[0] + args[1]

        elif len(args) == 2 and all(isinstance(x, float) for x in args):
            return args[0] + args[1]

        elif len(args) == 3 and all(isinstance(x, int) for x in args):
            return args[0] + args[1] + args[2]

        elif len(args) == 3 and isinstance(args[0], str):
            operacion, a, b = args

            if operacion == "+":
                return a + b
            elif operacion == "-":
                return a - b
            elif operacion == "*":
                return a * b
            elif operacion == "/":
                if b != 0:
                    return a / b
                else:
                    return "Error: división por cero"
            else:
                return "Operación no válida"

        else:
            return "Parámetros incorrectos"


#PrincipalP
def main():
    calc = Calculadora()

    def ejecutar_calculo():
        try:
            a = entrada_a.get()
            b = entrada_b.get()
            c = entrada_c.get()
            operacion = entrada_op.get()

            
            if operacion != "":
                resultado = calc.calcular(operacion, int(a), int(b))

            
            elif c != "":
                resultado = calc.calcular(int(a), int(b), int(c))

            
            elif "." in a or "." in b:
                resultado = calc.calcular(float(a), float(b))

            
            else:
                resultado = calc.calcular(int(a), int(b))

            etiqueta_resultado.config(text=f"Resultado: {resultado}")

        except ValueError:
            messagebox.showerror("Error", "Ingrese valores válidos")

    #Ventana
    ventana = tk.Tk()
    ventana.title("Calculadora - Sobrecarga de Métodos")
    ventana.geometry("360x380")

    #Entradas
    tk.Label(ventana, text="Valor A").pack()
    entrada_a = tk.Entry(ventana)
    entrada_a.pack()

    tk.Label(ventana, text="Valor B").pack()
    entrada_b = tk.Entry(ventana)
    entrada_b.pack()

    tk.Label(ventana, text="Valor C (solo para 3 enteros)").pack()
    entrada_c = tk.Entry(ventana)
    entrada_c.pack()

    tk.Label(ventana, text="Operación (+ - * /)").pack()
    entrada_op = tk.Entry(ventana)
    entrada_op.pack()

    #Botón
    tk.Button(ventana, text="Calcular", command=ejecutar_calculo).pack(pady=10)

    #Resultado
    etiqueta_resultado = tk.Label(ventana, text="Resultado:")
    etiqueta_resultado.pack()

    ventana.mainloop()


if __name__ == "__main__":
    main()