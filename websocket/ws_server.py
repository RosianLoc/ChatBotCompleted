import websockets
import socket
import asyncio
import json

HOST = "127.0.0.1"
PORT = 5001
WS_PORT = 5002

async def handle_websocket (websocket):
    print("Websocket Connected")

    # Connect TCP server
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # IPV4 and TCP Protocol
    client.connect((HOST, PORT))

    try:
        while True:
            # Send req
            msg = await websocket.recv()
            req = {"type": "chat", "question": msg}
            client.send(json.dumps(req).encode())

            # Receive resp
            data = client.recv(4096).decode()
            resp = json.loads(data)
            await websocket.send(resp.get("answer", "ERROR"))
    
    except websockets.exceptions.ConnectionClosed:
        print("Web client Disconnected")
    finally:
        client.close()

async def main ():
    async with websockets.serve(handle_websocket, "0.0.0.0", WS_PORT):
        print(f"Websocket running: //0.0.0.0:{WS_PORT}")
        await asyncio.Future()

if __name__ ==  "__main__":
    asyncio.run(main())


