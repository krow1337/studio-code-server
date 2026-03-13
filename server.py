import asyncio
import websockets
import base64
from datetime import datetime
import json
import os

PORT = int(os.environ.get("PORT", 8080))
connected_clients = set()

async def handler(websocket):
    client_id = id(websocket)
    connected_clients.add(websocket)
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Новый клиент #{client_id}")
    print(f"👥 Всего клиентов: {len(connected_clients)}")
    
    try:
        async for message in websocket:
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            try:
                data = json.loads(message)
                if data.get('type') == 'info':
                    print(f"[{timestamp}] 📱 {data.get('data')}")
            except:
                size_kb = len(message) / 1024
                print(f"[{timestamp}] 📸 Кадр от #{client_id} | Размер: {size_kb:.1f} KB")
                
    except websockets.exceptions.ConnectionClosed:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Клиент #{client_id} отключился")
    finally:
        connected_clients.remove(websocket)
        print(f"👥 Осталось клиентов: {len(connected_clients)}")

async def main():
    print("=" * 50)
    print("🚀 StudioCode Server запущен")
    print(f"📡 Порт: {PORT}")
    print("=" * 50)
    
    async with websockets.serve(handler, "0.0.0.0", PORT):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
