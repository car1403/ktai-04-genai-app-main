from db import get_client
from datetime import datetime, timedelta, timezone

client = get_client()


# data = [{}]
result = client.table("board").select("*").order("created_at", desc=True).execute()
kst = timezone(timedelta(hours=9))
for board in result.data:
    created_at = datetime.fromisoformat(board["created_at"])
    print(f"""
        id: {board['id']} \t
        title: {board['title']} \t
        content: {board['content']} \t
        created_at: {created_at.astimezone(kst).strftime("%Y-%m-%d %H:%M:%S")}
    """)