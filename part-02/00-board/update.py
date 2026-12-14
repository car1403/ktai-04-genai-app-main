from db import get_client

client = get_client()

board_id = input("수정할 메모 ID: ").strip()

record = {"title": "수정한 제목", "content": "수정한 내용"}

result = client.table("board").update(record).eq("id", board_id).execute()
print(result.data)
print(result.data[0])
