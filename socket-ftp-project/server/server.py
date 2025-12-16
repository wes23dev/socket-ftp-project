import socket
import os

# Configurações
HOST = '0.0.0.0'
PORT = 5000
BUFFER_SIZE = 4096
STORAGE_DIR = "storage"

def start_server():
    # Garante que a pasta storage existe
    if not os.path.exists(STORAGE_DIR):
        os.makedirs(STORAGE_DIR)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Permite reutilizar a porta caso o servidor reinicie rápido
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    
    print(f"[*] Server FTP running on port {PORT}...")
    print(f"[*] Files will be stored in: {os.path.abspath(STORAGE_DIR)}")

    while True:
        conn, addr = server.accept()
        try:
            data = conn.recv(BUFFER_SIZE).decode('utf-8')
            if not data: continue
            
            parts = data.split(" ", 1)
            command = parts[0].lower()

            # Comando: LISTAR
            if command == "listar":
                files = os.listdir(STORAGE_DIR)
                response = "\n".join(files) if files else "(Empty directory)"
                conn.send(response.encode('utf-8'))

            # Comando: EXCLUIR
            elif command == "excluir" and len(parts) > 1:
                filename = parts[1]
                filepath = os.path.join(STORAGE_DIR, filename)
                if os.path.exists(filepath):
                    os.remove(filepath)
                    conn.send(f"Success: '{filename}' deleted.".encode('utf-8'))
                else:
                    conn.send(f"Error: File '{filename}' not found.".encode('utf-8'))

            # Comando: ENVIAR
            elif command == "enviar" and len(parts) > 1:
                filename = os.path.basename(parts[1]) # Pega apenas o nome do arquivo
                filepath = os.path.join(STORAGE_DIR, filename)
                conn.send(b"READY") # Avisa o cliente que pode mandar os bytes
                
                with open(filepath, "wb") as f:
                    while True:
                        bytes_read = conn.recv(BUFFER_SIZE)
                        if not bytes_read: break
                        f.write(bytes_read)
                print(f"[+] File '{filename}' received.")

        except Exception as e:
            print(f"[!] Error: {e}")
        finally:
            conn.close()

if __name__ == "__main__":
    start_server()