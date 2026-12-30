import os
import random
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()
MIN_WIN_CALL = 15
MAX_WIN_CALL = 20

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
                if len(room["drawn"]) >= MAX_WIN_CALL:
                    for client in list(room["players"]):
                        await client.send_json({
                            "type": "round_complete",
                            "drawn": room["drawn"],
                            "callCount": len(room["drawn"]),
                        })
                    continue
                remaining = [n for n in range(1, 76) if n not in room["drawn"]]
                if remaining:
                    num = random.choice(remaining)
                    room["drawn"].append(num)
                    for client in list(room["players"]):
                        await client.send_json({
                            "type": "number_drawn",
                            "number": num,
                            "drawn": room["drawn"],
                            "canClaim": len(room["drawn"]) >= MIN_WIN_CALL,
                        })
                    if len(room["drawn"]) >= MAX_WIN_CALL:
                        for client in list(room["players"]):
                            await client.send_json({
                                "type": "round_complete",
                                "drawn": room["drawn"],
                                "callCount": len(room["drawn"]),
                            })
    except WebSocketDisconnect:
        room["players"].discard(websocket)
        if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
