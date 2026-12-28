import os
import random
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()

# rooms[room_id] = {"stake": int, "players": set[WebSocket], "drawn": list[int]}
rooms: dict[str, dict] = {}

@app.get("/health")
def health():
    return {"ok": True, "db_configured": bool(os.getenv("DATABASE_URL"))}

@app.websocket("/ws/{stake}")
async def bingo_ws(websocket: WebSocket, stake: int):
    await websocket.accept()
    room_id = f"stake_{stake}"
    room = rooms.setdefault(room_id, {"stake": stake, "players": set(), "drawn": []})
    room["players"].add(websocket)

    await websocket.send_json({"type": "joined", "roomId": room_id, "drawn": room["drawn"]})
    try:
        while True:
            msg = await websocket.receive_json()
            if msg.get("action") == "draw":
                remaining = [n for n in range(1, 76) if n not in room["drawn"]]
                if remaining:
                    num = random.choice(remaining)
                    room["drawn"].append(num)
                    for client in list(room["players"]):
                        await client.send_json({"type": "number_drawn", "number": num, "drawn": room["drawn"]})
    except WebSocketDisconnect:
        room["players"].discard(websocket)
