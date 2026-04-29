def veces_divisible(n):
    """Funcion que recibe como entrada un número entero positivo N y retorna la cantidad de veces sucesivas que N es divisible entre dos.
    Entradas y restricciones:
    -numero debe ser entero 
    salidas
    -veces sucesivas que el numero es divisible entre 2  """
    if type(n) != int or n<0:
        raise Exception("el numero debe ser entero y positivo")
    i=0
    while n %2 == 0:
        n = n // 2
        # me falto poner esto  n = n // 2  (es necesario porque necesito ir cambiando el valor de n en cada iteración para poder seguir verificando si aún es divisible entre 2)
        i+=1
        #i+1 no cambia el valor. Debe ser i += 1.
    return i
        
def main():
    """programa principal de la cantidad de veces sucesivas que N es divisible entre dos."""
    n = int(input("Escriba el numero del cual quere que se le retorne las veces que ese numero es divisible entre 2"))
    print(veces_divisible(n))

main()