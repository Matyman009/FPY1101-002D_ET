peliculas = {
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'accion', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',
False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficcion', 132, 'B', 'Ingles',
False],
}
cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
}

def menu ():
    print("========== MENÚ PRINCIPAL ==========\n1. Cupos por género\n2. Búsqueda de películas por rango de precio\n3. Actualizar precio de película\n4. Agregar película\n5. Eliminar película\n6. Salir\n=====================================")

def validacion_opciones(msj):
    while True:
        try:
            opcion= int(input(msj))
            if opcion <=0 or opcion >6:
                print("Debe seleccionar una opción válida")
            else:
                return opcion
        except:
            print("Debe seleccionar una opción válida")

def validacion_enteros_positivos (msj):
    while True:
        try:
            entero= int(input(msj))
            if entero <=0:
                print("Recuerda que el numero debe ser mayor a 0.")
            else:
                return entero
        except:
            print("Recuerda ingresar numeros.")

def validacion_espacios_vacios (msj):
    while True:
        validar= input(msj)
        if validar.strip() == "":
            print("El campo no puede estar vacio.")
        else:
            return validar

def busqueda_por_precio( precio_min, precio_max, peliculas, cartelera):
    encontrados= []
    for codigo in cartelera:
        precio= cartelera[codigo][0]
        cupos= cartelera[codigo][1]
        titulo= peliculas[codigo][0]
        if precio >= precio_min and precio <= precio_max and cupos > 0: 
            encontrados.append(f"{titulo}--{codigo}")

    if not encontrados:
        print("No hay peliculas con ese rango de precios.")
    else:
        encontrados.sort()
        for peliculas in encontrados:
            print(peliculas)


def cupos_generos (genero):
    encontrados= 0
    peliculas_del_genero= []
    genero_buscar= genero.lower()
    for codigo, gen_pelicula in peliculas.items():
        if gen_pelicula[1].lower() == genero_buscar:
            if codigo in cartelera:
                cupos= cartelera[codigo][1]
                titulo= peliculas[codigo][0]
                peliculas_del_genero.append(titulo)

                encontrados+=cupos
    print(f"Total de cupos encontrados del genero {genero}: {encontrados}")
    print(f"Siendo la pelicula {peliculas_del_genero}")

def buscar_codigo (codigo, cartelera):
    codigo =codigo.upper()
    for cod in cartelera:
        if cod == codigo:
            return True
    return False

def validad_s_o_n (msj):
    opcion= validacion_espacios_vacios(msj)
    if opcion.lower() == "s":
        return True
    elif opcion.lower() == "n":
        return False
    else:
        print("Repita")

def actualizar_precio ():
    while True:
        codigo_pelicula= validacion_espacios_vacios("Ingresa el codigo de la pelicula: ")
        codigo_pelicula= codigo_pelicula.upper()
        if buscar_codigo(codigo_pelicula, cartelera):
            nuevo_precio= validacion_enteros_positivos ("Ingresa el nuevo precio: ")
            cartelera[codigo_pelicula][0]= nuevo_precio
            pregunta= validad_s_o_n("¿Desea actualizar otro precio (s/n)?")
            if pregunta is True:
                continue
            elif pregunta is False:
                return 
            
        else:
            print("No se encontro el codigo.")    

def validar_clasificacion (ingresar_clasificacion):
    while True:
        clasificacion= ["A","B","C"]
        ingresar_clasificacion= validacion_espacios_vacios("Ingresa la clasificacion: ")
        ingresar_clasificacion= ingresar_clasificacion.upper()
        for ingresar_clasificacion in clasificacion:
            if ingresar_clasificacion in clasificacion:
                return clasificacion
            else:
                print("No se encontro")

def validar_mayor_o_igual_a_0 (msj):
    while True:
        try:
            numero= int(input(msj))
            if numero>=0:
                return numero
            else:
                print ("El numero no puede ser menos a 0.")
        except:
            print("Recuerda ingresar numeros.")

def agregar_pelicula(cartelera,peliculas):
    codigo= validacion_espacios_vacios("Ingresa el codigo:")
    codigo= codigo.upper()
    if buscar_codigo (codigo, cartelera):
        print("El codigo ya existe.")
        return
    else:
        titulo= validacion_espacios_vacios("Ingresa el titulo: ").lower()
        genero= validacion_espacios_vacios("Ingresa el genero: ")
        duracion= validacion_enteros_positivos("Ingresa la duracion en minutos: ")
        clasificacion= validar_clasificacion("Ingresa la clasificacion: ")
        idioma= validacion_espacios_vacios("Ingresa el idioma: ").capitalize()
        es_3d= validad_s_o_n("La pelicula es 3D? (s/n): ")
        precio= validacion_enteros_positivos("Ingresa el precio: ")
        cupos= validar_mayor_o_igual_a_0("Ingresa los cupos de la pelicula: ")
        peliculas[codigo]= [titulo,genero,duracion,clasificacion,idioma,es_3d]
        cartelera[codigo]= [precio,cupos]
        print("Se añadio correctamente la pelicula.")

def eliminar_pelicula (codigo, peliculas, cartelera):
    codigo= codigo.upper()
    if buscar_codigo (codigo,cartelera):
        del peliculas[codigo]
        del cartelera[codigo]
        return True                        
    return False

def opcion1 ():
    if len(peliculas) ==0:
        print("No hay peliculas disponibles.")
    else:
        genero= validacion_espacios_vacios("Ingresa el genero: ")
        cupos_generos(genero)
        return

def opcion2():
    if len(peliculas) ==0:
        print("No hay peliculas disponibles.")
    else:
        precio_min= validacion_enteros_positivos("Ingresa el precio minimo: ")
        precio_max= validacion_enteros_positivos("Ingresa el precio maximo: ")
        busqueda_por_precio(precio_min,precio_max, peliculas, cartelera)

def opcion3():
    if len(peliculas) ==0:
        print("No hay peliculas disponibles.")
    else:
        actualizar_precio()

def opcion4():
    agregar_pelicula(cartelera,peliculas)
    
def opcion5():
    codigo= validacion_espacios_vacios("Ingresa el codigo: ")
    codigo= codigo.upper()
    resultado= eliminar_pelicula(codigo,peliculas,cartelera)
    if resultado is True:
        print("Se elimino correctamente la pelicula.")
    else:
        print("Codigo no exite.")
    



def leer_opciones ():
    opcion= validacion_opciones("Ingresa una opcion: ")
    if opcion==1:
        opcion1()
        return opcion
    elif opcion==2:
        opcion2()
    elif opcion == 3:
        opcion3()
    elif opcion==4:
        opcion4()
    elif opcion==5:
        opcion5()

while True:
    menu()
    leer_opciones()