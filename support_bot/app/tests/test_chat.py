from app.services.bot import DEFAULT, get_bot_reply


async def new_chat(client, headers) -> int:
    return (await client.post("/chat/session", headers=headers)).json()["id"]


async def test_create_session(client, headers):
    r = await client.post("/chat/session", headers=headers)
    assert r.status_code == 201
    assert r.json()["id"] > 0


async def test_message_and_history(client, headers):
    sid = await new_chat(client, headers)
    r = await client.post("/chat/message", headers=headers, json={"session_id": sid, "text": "Где доставка?"})
    assert r.status_code == 200
    history = (await client.get(f"/chat/history/{sid}", headers=headers)).json()
    assert [m["sender"] for m in history] == ["user", "bot"]
    assert history[0]["text"] == "Где доставка?"


async def test_empty_message(client, headers):
    sid = await new_chat(client, headers)
    r = await client.post("/chat/message", headers=headers, json={"session_id": sid, "text": "   "})
    assert r.status_code == 422


async def test_foreign_and_missing_session(client, headers, auth):
    sid = await new_chat(client, headers)
    other = await auth("intruder")
    assert (await client.get(f"/chat/history/{sid}", headers=other)).status_code == 403
    assert (await client.get("/chat/history/999", headers=headers)).status_code == 404


def test_default_reply():
    assert get_bot_reply("абракадабра") == DEFAULT
