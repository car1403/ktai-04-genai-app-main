from db import get_client

client = get_client()
result = client.table("learning_notes").select("*").execute()
# print(result.data)

for data in result.data:
    print(f"{data['id']}\t{data['title']}\t{data['content']}\t{data['created_at']}")