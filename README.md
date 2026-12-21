PROGRAMA PARA CALCULAR EL VALOR DE UNA COMPRA
Estudiantes: 
Juan Estban Valencia
Victor Gomez Ballesteros
Sergio Luis

Es un programa desarrollado en python que nos permite validar el subtotal de cada producto y el total de una venta, también nos permite alidar los precios y las cantidades para detectar algun producto invalido.

ENTRADAS: El nombre, el precio y la cantidad
PROCESO: Primero organizamos los productos en una lista, luego el programa calcula el subtotal de cada productu multiplicando el cuaderno por 2 y el lápiz por 3, luego validamos que los precios y las cantidades fueran validos y por último se suman los subtotales para obtener el total de la compra.
SALIDA: El programa muestra el nombre de cada produto y su respectio valor y el valor total de la compra, también si algun producto no coincide sale un mensaje con 'Producto inválido"

1.Crear una lista con los productos, cantidad y precio.
2.Crear una función que permita calcular el subtotal multiplicando el precio por la  cantidad y realizamos la prueba con print.
3.Crear una variable acumuladora total que inicia en cero.
4.Despues crear el ciclo for que recorre los productos de la lista
5 En if creamos la condición que valida los precios y las cantidades donde si el precio es menor que cero o la cantidad es menor o igual que cero o si un numero es decimal sale un mensaje que dice "Producto inválido"
6.Si el producto no es valido muestra producto inválido y continuamos con el siguiente producto.
7.Si los datos son validos se calcula el subtotal con la función calcular_subtotal (precio, cantidad)
8.Sumamos el total del compra más el subtotal
9.Mostramos con print el nombre del producto y su subtotal.
10.Fuera del ciclo, mostramos con print el total de la compra.

Cuaderno 10000
Lápiz 6000
Total de compra: 16000

Nos mostraria el texto "Producto inválido" y el total de la compra serian 10000 esto debido a que la cantidad debe ser un número entero mayor a cero, en este caso la cantidad del lápiz es cero lo cual no se sumaria y no temdria ningún valor en el total de la compra.