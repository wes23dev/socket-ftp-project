
---

# Simple FTP Application (Socket Programming)
This project implements a simplified File Transfer Protocol (FTP) using **TCP Sockets** in Python. It allows users to list files on a server, upload new files, and delete existing ones via command-line arguments.


## 🚀 How to Run
### 1. Start the ServerFirst, navigate to the server directory and start the script. The server will create a `storage/` folder automatically if it doesn't exist.

```bash
cd server
python server.py

```

* The server will start listening on port 5000. *

### 2. Run the Client
Open a **new terminal** window, navigate to the client directory, and use the following commands:

#### **A. List Files**
Shows all files currently stored in the server's `storage/` folder.

```bash
python client.py 127.0.0.1 listar

```

#### **B. Send (Upload) a File**
Uploads a local file to the server.

```bash
# Usage: python client.py <IP> enviar <filename>
python client.py 127.0.0.1 enviar test_file.txt

```

#### **C. Delete (Excluir) a File**
Removes a specific file from the server's storage.

```bash
# Usage: python client.py <IP> excluir <filename>
python client.py 127.0.0.1 excluir test_file.txt

```

---

## 🛠️ Technical Details*
 **Protocol:** TCP (`SOCK_STREAM`) - chosen to ensure reliable data transfer without loss or corruption.
* **Buffer Size:** 4096 bytes for efficient memory usage during file streams.
* **Error Handling:** The server validates if a file exists before deletion and handles connection drops gracefully.
* **Architecture:** Client-Server model.

---

## 📝 Requirements* Python 3.x
* Standard libraries only (`socket`, `os`, `sys`)

---

### Dica para a Apresentação:Se você for apresentar em computadores diferentes no laboratório:

1. Descubra o IP do computador que está rodando o `server.py` (use `ipconfig` no Windows ou `ifconfig` no Linux).
2. No comando do cliente, substitua `127.0.0.1` pelo IP real da máquina servidor.
