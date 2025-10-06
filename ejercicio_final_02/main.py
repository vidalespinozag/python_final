import modulo_listas as ml

print("\n=== CASO 1 ===")
lista1 = ml.generar_lista_aleatoria(6)
no_repetidos1 = ml.obtener_no_repetidos(lista1)
ml.ordenar_lista(no_repetidos1)
ml.mayor_par(no_repetidos1)

print("\n=== CASO 2 ===")
lista2 = ml.generar_lista_aleatoria(4)
no_repetidos2 = ml.obtener_no_repetidos(lista2)
ml.ordenar_lista(no_repetidos2)
ml.mayor_par(no_repetidos2)
