import socket, json

HOST = "192.168.1.5"
PORT = 5001

def client_req():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    while True:
        question = input("You: ")
        req = {"type": "chat", "question": question}
        client_socket.sendall(json.dumps(req).encode())

        data = client_socket.recv(4096).decode()
        resp = json.loads(data)
        print("Bot:", resp.get("answer"))

        if question.lower() in ["exit", "out", "close", "thanks"]:
            break

    client_socket.close()

client_req()
