import socket
import threading
import json
import os
from datetime import datetime

HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 5000))

def handle_client(conn, addr):
    print(f"[{datetime.now().isoformat()}] Connected: {addr}", flush=True)
    try:
        data = b""
        while True:
            chunk = conn.recv(1024)
            if not chunk:
                break
            data += chunk
            try:
                payload = json.loads(data.decode("utf-8").strip())
                print(f"[{datetime.now().isoformat()}] Data: {payload}", flush=True)
                ack = json.dumps({"status": "ok", "received": payload}) + "\n"
                conn.sendall(ack.encode("utf-8"))
                data = b""
            except json.JSONDecodeError:
                pass
    except Exception as e:
        print(f"Error: {e}", flush=True)
    finally:
        conn.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"TCP server listening on {HOST}:{PORT}", flush=True)
    while True:
        conn, addr = server.accept()
        t = threading.Thread(target=handle_client, args=(conn, addr))
        t.daemon = True
        t.start()

if __name__ == "__main__":
    main()
