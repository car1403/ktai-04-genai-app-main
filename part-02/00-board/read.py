from datetime import datetime, timedelta, timezone
from db import get_client

client = get_client()

kst = timezone(timedelta(hours=9))

board_id = input("한 건 조회할 ID를 붙여 넣으세요: ").strip()
result = client.table("board").select("*").eq("id", board_id).execute()
# result ->  data = [{}]
# result.data ->    [{}]
# result.data[0]  -> {}

board = result.data[0]
# UTC
created_at = datetime.fromisoformat(board["created_at"])
print(f"""
    id: {board['id']} \t
    title: {board['title']} \t
    content: {board['content']} \t
    created_at: {created_at.astimezone(kst).strftime("%Y-%m-%d %H:%M:%S")}
""")
