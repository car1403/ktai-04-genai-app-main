from db import get_client
from datetime import datetime, timedelta, timezone

client = get_client()

# UTC(Coordinated Universal Time) 를 기준으로 한국은 +9
now = datetime.now(timezone(timedelta(hours=9)))

record = {
    "id": now.strftime("%Y%m%d%H%M%S%f"),
    "name": "바지", 
    "price": 20000,
    "rate": 2.3
    }
result = client.table("item").insert(record).execute()

print(result) # data = [{}]
print(result.data) # [{}]
print(result.data[0]) # {}
print(result.data[0]['id'])
print(result.data[0]['name'])
print(result.data[0]['price'])
print(result.data[0]['rate'])
print(result.data[0]['created_at'])
print(result.data[0]['updated_at'])