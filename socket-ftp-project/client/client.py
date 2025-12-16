import socket
import sys
import os

BUFFER_SIZE = 4096

def main():
    if len(sys.argv) < 3:
        print("Usage: python client.py <IP> <command> <filename(optional)>")
        return

    server_ip = sys.argv[1]
    port = 5000
    command_type = sys.argv[2].lower()
    
    # Reconstrói a string do comando para enviar ao servidor
    full_command = " ".join(sys.argv[2:])

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((server_ip, port))

        if command_type == "listar":
            client.send(full_command.encode('utf-8'))
            response = client.recv(BUFFER_SIZE).decode('utf-8')
            print("\n--- SERVER FILES ---")
            print(response)

        elif command_type == "excluir":
            client.send(full_command.encode('utf-8'))
            response = client.recv(BUFFER_SIZE).decode('utf-8')
            print(response)

        elif command_type == "enviar":
            if len(sys.argv) < 4:
                print("Error: Missing filename.")
                return
            
            filename = sys.argv[3]
            if not os.path.exists(filename):
                print(f"Error: Local file '{filename}' not found.")
                return

            client.send(full_command.encode('utf-8'))
            
            # Espera o OK do servidor
            ack = client.recv(BUFFER_SIZE)
            if ack == b"READY":
                with open(filename, "rb") as f:
                    while True:
                        chunk = f.read(BUFFER_SIZE)
                        if not chunk: break
                        client.sendall(chunk)
                print(f"Success: File '{filename}' sent.")

    except Exception as e:
        print(f"[!] Connection error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    main()