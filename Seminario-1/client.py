import socket
import os 
from datetime import datetime 
import mss
import keyboard

SERVER_IP = "127.0.0.1"
SERVER_PORT = 9870
BUFFER_SIZE = 65507

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def capture_and_send_screenshot():
    print("Tecla Print Screen detectada! Capturando tela...")
    
    filename = "" 
    try:
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"temp_screenshot_{timestamp}.png"

        with mss.mss() as sct:
            sct.shot(output=filename) 
            print(f"Screenshot temporária salva como: {filename}")

        print("Enviando imagem para o servidor...")

        with open(filename, "rb") as f:
            while True:
                chunk = f.read(BUFFER_SIZE)
                if not chunk:
                    break
                client_socket.sendto(chunk, (SERVER_IP, SERVER_PORT))

        client_socket.sendto(b'--END--', (SERVER_IP, SERVER_PORT))
        print("Envio concluído!")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")
    finally:
       
        if filename and os.path.exists(filename):
            os.remove(filename)
            print(f"Arquivo temporário '{filename}' removido.")


keyboard.add_hotkey('print screen', capture_and_send_screenshot, suppress=True)
print("Programa em execução. Pressione 'Print Screen' para enviar uma captura.")
print("Pressione 'ESC' para sair.")
keyboard.wait('esc')
print("Programa finalizado.")