def cifrado_cesar(texto, llave, modo):
    """
    Función que encripta o desencripta un texto usando el Cifrado César.
    
    Args:
        texto (str): El mensaje a procesar.
        llave (int): El número de desplazamiento (la clave).
        modo (str): 'E' para encriptar, 'D' para desencriptar.
        
    Returns:
        str: El resultado final.
    """
    resultado = ""
    
    # Si vamos a desencriptar, simplemente invertimos la llave (ej: 3 se vuelve -3)
    if modo == 'D':
        llave = -llave

    for letra in texto:
        # Solo procesamos letras, ignoramos espacios, números o símbolos
        if letra.isalpha():
            # Determinamos si es mayúscula o minúscula para usar la base ASCII correcta
            # 'A' es 65 en ASCII, 'a' es 97
            inicio_ascii = ord('A') if letra.isupper() else ord('a')
            
            # 1. Convertimos la letra a un número de 0 a 25 (ord(letra) - inicio_ascii)
            # 2. Sumamos la llave (desplazamiento)
            # 3. Usamos módulo 26 (%) para que si pasa de la 'Z' vuelva a la 'A'
            posicion_original = ord(letra) - inicio_ascii
            nueva_posicion = (posicion_original + llave) % 26
            
            # Convertimos de nuevo a carácter
            nuevo_caracter = chr(inicio_ascii + nueva_posicion)
            resultado += nuevo_caracter
        else:
            # Si no es letra (espacio, punto, etc.), lo dejamos igual
            resultado += letra
            
    return resultado

def main():
    print("--- 🔐 Herramienta de Cifrado César 🔐 ---")
    
    while True:
        print("\n¿Qué deseas hacer?")
        print("1. Cifrar mensaje")
        print("2. Descifrar mensaje")
        print("3. Salir")
        
        opcion = input("Selecciona una opción (1/2/3): ")
        
        if opcion == '3':
            print("¡Hasta luego!")
            break
            
        if opcion not in ['1', '2']:
            print("Opción no válida, intenta de nuevo.")
            continue
            
        mensaje = input("Ingresa el mensaje: ")
        
        # Validación para asegurar que la llave sea un número
        while True:
            try:
                llave = int(input("Ingresa la llave numérica (ej: 3, 5, 12): "))
                break
            except ValueError:
                print("Por favor, ingresa un número entero válido.")

        modo = 'E' if opcion == '1' else 'D'
        
        resultado = cifrado_cesar(mensaje, llave, modo)
        
        print("\n" + "="*30)
        print(f"RESULTADO: {resultado}")
        print("="*30)

if __name__ == "__main__":
    main()