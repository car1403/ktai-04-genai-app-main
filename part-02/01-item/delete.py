from db import get_client

client = get_client()
item_id = input("본인이 만든 삭제 대상 ID: ").strip()

result = client.table("item").delete().eq("id", item_id).execute()
# result ->  data = [{}]
# result.data ->    [{}]
# result.data[0] ->  {}

print("삭제한 행:", result.data[0]) # {}

result = client.table("item").select("*").eq("id", item_id).execute()
print("삭제 후 조회:", result.data)
