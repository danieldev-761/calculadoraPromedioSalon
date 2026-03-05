def ProgramaCalculadoraPromedio():
   
    estudiantes= []
    id_actual= 1
    cantidad_notas =3
    

    
    while True:
        print('''
              --------------- CALCULADORA DE NOTAS ---------------
                1. Calcular promedio de una asignatura
                2. Ver registros
                3. Salir
              --------------------------------------------------\n
              
              
              ''')
        
        try:
            
            opcion= int(input("Ingresa una opción del menú: "))
            
            if 0<opcion<=2:
                
                match opcion:
                    
                    case 1:

                        numero_estudiantes= int(input("Ingrese número de estudiantes en el aula: "))
                        
                        for i in range(numero_estudiantes):

                            nombre= str(input("¿Cuál es su nombre? "))
                                                
                            notas= []
                            i= 0
                            for i in range(cantidad_notas):
                                nota= float(input(f"Ingresa {i+1}° nota: "))

                                if nota>0:
                                    notas.append(nota)
                                
                                    i+=1
                                else:
                                    print("Error: La nota debe ser un número positivo")
                                    break
                                
                                
                            
                            promedio= calcularPromedio(notas, cantidad_notas)
                            aprobado= True if promedio>=3 else False
                            
                            estudiante = {
                            "id": id_actual,
                            "nombre": nombre,
                            "notas": notas,
                            "promedio": promedio,
                            "aprobado": aprobado
                        }
                        
                            estudiantes.append(estudiante)
                            id_actual += 1
                                
                            cargar_registros(estudiantes)
                        
                        calcularPromedioGeneral(estudiantes, numero_estudiantes)


                    case 2:
                        
                        if estudiantes!=[]:
                            
                            print("Cargando registros de estudiantes...")
                            cargar_registros(estudiantes)
                        else:
                            print("Base de datos vacía. Volviendo al menú principal...")
                        

                    case 3:
                        print("¡Gracias por usar nuestro programa! Vuelva pronto")
                        break

            else:
                print("Error: Opción no válida")

        except ValueError:
            print("Error: Campos con valores erróneos")
            
            
            
            
def calcularPromedio(notas, cantidad_notas):
    promedio= round(((sum(notas))/cantidad_notas), 2)
    return promedio
    
def cargar_registros(estudiantes):
    print("\nREGISTROS GUARDADOS:\n")
    print("ID  | ESTUDIANTE | NOTAS | PROMEDIO | APROBADO")
    print("--------------------------------------------------")
        
    for est in estudiantes:
            print(f"  {est['id']}  | {est['nombre']} |    {est['notas']} |    {est['promedio']} |    {est['aprobado']}")
    print("--------------------------------------------------")

def calcularPromedioGeneral(estudiantes, numero_estudiantes):
    for est in estudiantes:
        suma_promedios+= {est['promedio']}

    promedio_general= suma_promedios/numero_estudiantes

    print(f"Promedio general del salón de clases: {promedio_general}")

    
ProgramaCalculadoraPromedio()