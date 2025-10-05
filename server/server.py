import socket, json
from api_chatbot import ask_bot

HOST = "0.0.0.0"
PORT = 5001

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # IPV4 and TCP Protocol
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) # Take port
server_socket.bind((HOST, PORT))
server_socket.listen()  # Start socket

print(f"Socket run at: {HOST}:{PORT}")

while True:
    conn, addr = server_socket.accept()
    print(f"Connected from: {addr}")

    while True: 
        data = conn.recv(4096).decode() #Recieve data 4096 bytes
        if not data:
            break

        try:
            req = json.loads(data)
            if req["type"] == "chat":
                if req["question"].lower() in ["exit", "out", "close", "thanks"]:
                    resp = {"type": "reply", "answer": "Goodbye!"}
                    conn.sendall(json.dumps(resp).encode())
                    break
                else:
                    answer = ask_bot(req["question"])
                    resp = {"type": "reply", "answer": answer}
                    conn.sendall(json.dumps(resp).encode())
        except Exception as e:
            conn.sendall(json.dumps({"type": "error", "msg": str(e)}).encode())

    conn.close()
