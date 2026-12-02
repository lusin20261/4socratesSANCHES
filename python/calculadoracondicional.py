print("================================")
print("   MI CALCULADORA  ")
print("================================")

while True:
        print("")
        print("¿Que operasion deseas realizar?")
        print("1. sumar")
        print("2. restar")
        print("3. multiplicacion")
        print("4. division")
        print ("5. salir")
        print("------------------------------------")

        opcion = input("elige una opcion: ")
        if opcion == "1":
          num1 = input("ingresa el orimer numero: ")
          num1 = int(num1)
          num2 = input("ingresa el segundo numero: ")
          num2 = int(num2)
          print("el resultado de la suma es:",num1+num2)

        elif opcion == "2":
          num1 = input("ingresa el primer numero: ")
          num1 = int(num1) 
          num2 = input("ingrsa el segundo numero: ")
          num2 = int(num2)
          print("El resultado de la resta es:",num1-num2)
      
        elif opcion ==  "3":
          num1 = input("ingresa el primer numero: ")
          num1 = int(num1)
          num2 = input("ingresa el segundo numero: ")
          num2 = int(num2)
          print("el resultado de la multiplicacion:",num1*num2)
            
        elif opcion == "4":
          num1 = input("ingresa el primer numero: ")
          num1 = int(num1)
          num2 = input("ingresa el segundo numero:")
          num2 = int(num2)
          print("el resultado de la division:",num1/num2)

        elif opcion == "5":
          print("¡Grasias por usar la calculadora¡")
          break  

        else:
          print("Opcion incorrecta. Intenta nuevamente.")

print("==========================")
print("     ¡HASTA PRONTO¡")
print("==========================")