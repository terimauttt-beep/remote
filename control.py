import asyncio
import websockets

# List of connected clients
connected_clients = set()

async def handler(websocket, path):
    # Register client
    connected_clients.add(websocket)
    print("Phone connected")

    try:
        async for message in websocket:
            print(f"Received from phone: {message}")
    except websockets.exceptions.ConnectionClosed:
        print("Phone disconnected")
    finally:
        connected_clients.remove(websocket)

async def send_command(command: str):
    if connected_clients:
        print(f"Sending command: {command}")
        await asyncio.wait([ws.send(command) for ws in connected_clients])
    else:
        print("No phone connected")

async def main():
    # Start WebSocket server on port 8080
    async with websockets.serve(handler, "0.0.0.0", 8080):
        print("Server started on ws://0.0.0.0:8080")
        while True:
            # Simple CLI loop to send commands
            cmd = input("Enter command (RING/VIBRATE): ").strip().upper()
            await send_command(cmd)

if __name__ == "__main__":
    asyncio.run(main())
