from utils.helpers import *
from utils import db_manager
import sys
def mostrar_tabla(productos):
    if not productos:
        print("No hay productos para mostrar.")
        return
    
    print(f"{'ID':<5} {'NOMBRE':<20} {'DESCRIPCION':<30} {'CANTIDAD':<10} {'PRECIO':<10} {'CATEGORIA':<15}")
    print("-" * 65)
    for prod in productos:
        print (f"{prod[0]:<5} {prod[1]:<20} {prod[2]:<30} {prod[3]:<10} {prod[4]:<10} {prod[5]:<15}")
    print("-" * 65)
    
def menu_registrar ():
    imprimir_titulo("Registrar nuevo producto")
    nombre= validar_input_string("Ingrese el nombre del producto: ")
    desc=input("Ingrese la descripcion del producto (opcional): ").strip()
    categ=validar_input_string("Ingrese la categoria: ")
    cantidad=validar_input_int("Ingrese la cantidad: ")
    precio=validar_input_float("Ingrese el precio unitario: ")
    
    if db_manager.registrar_producto(nombre, desc, categ, cantidad, precio):
        imprimir_exito("Producto registrado exitosamente.")

def menu_mostrar():
    imprimir_titulo("Lista de productos")
    productos=db_manager.obtener_productos()
    mostrar_tabla(productos)

def menu_actualizar():
    imprimir_titulo("Actualizar producto")
    menu_mostrar()
    id_prod=validar_input_int("Ingrese el ID del producto a modificar")
    producto_actual=db_manager.buscar_producto_id(id_prod)
    if not producto_actual:
        imprimir_error("Producto no encontrado.")
        return
    print (f"Editando: {producto_actual[1]}")
    print ("Deje en blanco para mantener el valor actual.")
    
    nuevo_nombre=input(f"Nombre ({producto_actual[1]}): ").strip() or producto_actual[1]
    nuevo_desc=input(f"Descripcion ({producto_actual[2]}): ").strip() or producto_actual[2]
    nuevo_categ=input(f"Categoria ({producto_actual[5]}): ").strip() or producto_actual[5]
    cant_str=input(f"Cantidad ({producto_actual[3]}): ").strip()
    nueva_cant=int(cant_str) if cant_str.isdigit() else producto_actual[3]
    precio_str=input(f"Precio ({producto_actual[4]}): ").strip()
    nuevo_precio=float(precio_str) if precio_str else producto_actual[4]
    if db_manager.actualizar_producto(id_prod, nuevo_nombre, nuevo_desc, nueva_cant, nuevo_precio, nuevo_categ):
        imprimir_exito("Producto actualizado exitosamente.")
    else:
        imprimir_error("No se pudo actualizar el producto.")
        
def menu_eliminar():
    imprimir_titulo("Eliminar producto")
    menu_mostrar()
    id_prod=validar_input_int("Id del producto a eliminar")
    confirm=input(f"Seguro que desea eliminar el ID {id_prod}? (s/n): ").lower()
    if confirm=='s':
        if db_manager.eliminar_producto(id_prod):
            imprimir_exito("Producto eliminado exitosamente.")
        else:
            imprimir_error("No se pudo eliminar el producto.")

def menu_buscar():
    imprimir_titulo("Busqueda de productos")
    print("1. Buscar por ID")
    print("2. Buscar por texto (nombre o categoria)")
    opcion=input("Seleccione una opcion: ")
    if opcion=="1":
        id_prod=validar_input_int("ID del producto a buscar")
        res=db_manager.buscar_producto_id(id_prod)
        if res:
            mostrar_tabla([res])
        else:
            imprimir_error("No encontrado.")
    elif opcion=="2":
        termino=validar_input_string("Termino de busqueda")
        res=db_manager.buscar_producto_texto(termino)
        mostrar_tabla(res)
    else:
            imprimir_error("Opcion invalida.")

def menu_reporte():
    imprimir_titulo("Reporte de inventario")
    limite= validar_input_int("Ingrese el limite de stock para el reporte")
    res=db_manager.report_bajo_stock(limite)
    if res:
        imprimir_exito(f"Se encontraron {len(res)} productos bajo el limite de {limite}.")
        mostrar_tabla(res)
    else:
        imprimir_exito("Todos los productos tienen stock suficiente.")
        
def main():
    db_manager.inicializar_db()
    while True:
        print("\n" + "="*30)
        print("  SISTEMA DE INVENTARIO  ")
        print("="*30)
        print("1. Registrar nuevo producto")
        print("2. Mostrar todos los productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto")
        print("6. Reporte de bajo stock")
        print("7. Salir")
        opcion=input("\nSeleccione una opcion: ")
        if opcion=="1":
            menu_registrar()
        elif opcion=="2":
            menu_mostrar() 
        elif opcion=="3":  
            menu_actualizar()
        elif opcion=="4":  
            menu_eliminar()
        elif opcion=="5":  
            menu_buscar()
        elif opcion=="6":  
            menu_reporte()
        elif opcion=="7":
            imprimir_titulo("Saliendo del sistema. ¡Hasta luego!")
            sys.exit()
        else:
            imprimir_error("Opcion invalida. Intente de nuevo.")
if __name__=="__main__":
    main()