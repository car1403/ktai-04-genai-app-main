from db import get_client

client = get_client()
board_id = input("본인이 만든 삭제 대상 ID: ").strip()

result = client.table("board").delete().eq("id", board_id).execute()
# result ->  data = [{}]
# result.data ->    [{}]
# result.data[0] ->  {}

print("삭제한 행:", result.data[0]) # {}

result = client.table("learning_notes").select("*").eq("id", board_id).execute()
print("삭제 후 조회:", result.data)
