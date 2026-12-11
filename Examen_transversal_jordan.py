


herramientas = {
"H001": [ "Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
"H002": [ "Martillo Carpintero", "Manual", "martillo", "Staley", "USA", False ],
"H003": [ "Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
"H004": [ "Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
"H005": [ "Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
"H006": [ "Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True]
}



bodega = {

  "H001": [ 89990, 8],
  "H002": [ 12990, 15 ],
  "H003": [ 149990, 3],
  "H004": [ 199990, 0],
  "H005": [ 34990, 6],
  "H006": [ 79990, 4]

}





def mostrar_menu():
    
  print("========== MENÚ PRINCIPAL ==========")
  print("1. Unidades por categoría")
  print("2. Búsqueda de herramientas por rango de precio")
  print("3. Actualizar precio de herramienta")
  print("4. Agregar herramienta")
  print("5. Eliminar herramienta")
  print("6. Salir")
  print("====================================")
  






def leer_opcion():

  numero = 0
  while numero < 1 or numero >6:
    try:
      
      numero = int(input("Ingrese opción: "))
      if numero < 1 or numero >6:
        print("Ingrese un valor en el rango (1/6)")
        return 

    except ValueError:
      print("Ingrese un valor entero")
      return

  return numero



def buscar_codigo(diccionario, codigo):
  
  for clave in diccionario:
    if clave == codigo:
      return True
    
  return False



def unidades_categoria(dato, stock, categoria):
  
  total = 0
  for clave in dato:
    if dato[clave][1].lower() == categoria.lower():
      total += stock[clave][1]

  print("El total de unidades disponibles es: ", total)



opcion = 0
while opcion != 6:
  
  mostrar_menu()
  opcion = leer_opcion()

  if opcion == 1:

    categoria = input("Ingrese categoría a consultar: ").upper()
    unidades_categoria(herramientas, bodega, categoria)

  elif opcion == 2:
       
       try:
           p_min = int(input("Ingrese precio mínimo: "))
       except ValueError:
         print("Debe ingresar valores enteros ")

       try:
          p_max = int(input("Ingrese precío maximo: "))
       except ValueError:
         print("Debe ingresar valores enteros ")
         
  elif opcion == 3:
    print("En mantenimiento")
  elif opcion == 4:
    print("En mantenimiento")
  elif opcion == 5:
    print("En mantenimiento")
  

print("Programa finalizado.")




