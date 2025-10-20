import websockets
import socket
import asyncio
import json

HOST = "0.0.0.0"
PORT = 5001
WS_PORT = 5002

async def handle_websocket(websocket):
    print("Websocket Connected")

    # Kết nối TCP một lần
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("192.168.1.5", PORT))
    client.settimeout(5)  # tránh treo recv mãi mãi

    try:
        while True:
            msg = await websocket.recv()
            req = {"type": "chat", "question": msg}
            client.sendall(json.dumps(req).encode())

            # Nhận phản hồi từ TCP
            data = client.recv(4096).decode()
            if not data:
                await websocket.send("⚠️ TCP server closed connection.")
                break

            resp = json.loads(data)
            await websocket.send(resp.get("answer", "ERROR"))

    except websockets.exceptions.ConnectionClosed:
        print("Web client disconnected")
    except Exception as e:
        print("Error:", e)
    finally:
        client.close()


async def main ():
    async with websockets.serve(handle_websocket, "0.0.0.0", WS_PORT):
        print(f"Websocket running: //0.0.0.0:{WS_PORT}")
        await asyncio.Future()

if __name__ ==  "__main__":
    asyncio.run(main())


