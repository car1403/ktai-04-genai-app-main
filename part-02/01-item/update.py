from datetime import datetime, timezone

from db import get_client

client = get_client()

item_id = input("수정할 메모 ID: ").strip()

record = {
          "name": "티셔츠", 
          "price": 90000, 
          "rate": 5.5, 
          "updated_at": datetime.now(timezone.utc).isoformat()
          }

result = client.table("item").update(record).eq("id", item_id).execute()
print(result.data)
print(result.data[0])
