import socket
import os
from datetime import datetime


HOST_IP = "0.0.0.0"  
HOST_PORT = 9870
BUFFER_SIZE = 65536  
SAVE_FOLDER = "capturas_recebidas" 


try:
    print(f"Verificando se a pasta '{SAVE_FOLDER}' existe...")
    os.makedirs(SAVE_FOLDER, exist_ok=True)
    print("Pasta pronta.")
except OSError as e:
    print(f"Erro ao criar a pasta: {e}")
    exit()


server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST_IP, HOST_PORT))

print(f"✅ Servidor UDP em execução em {HOST_IP}:{HOST_PORT}")
print("Aguardando o recebimento de uma imagem...")

try:
    while True:
       
        first_chunk, client_addr = server_socket.recvfrom(BUFFER_SIZE)
        
        print(f"\nRecebendo nova imagem de: {client_addr}")
        
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"captura_{timestamp}.png"
        filepath = os.path.join(SAVE_FOLDER, filename)
        
        print(f"Salvando como: {filepath}")
        
       
        with open(filepath, "wb") as f:
            f.write(first_chunk)
            
            while True:
                chunk, _ = server_socket.recvfrom(BUFFER_SIZE)
                
                if chunk == b'--END--':
                    print("✅ Imagem recebida e salva com sucesso!")
                    break
                
               
                f.write(chunk)

except KeyboardInterrupt:
    print("\nServidor interrompido pelo usuário.")
finally:
    # Fecha o socket ao finalizar o programa
    server_socket.close()
    print("Socket do servidor fechado.")