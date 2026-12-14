from db import get_client
from datetime import datetime, timedelta, timezone

client = get_client()

# UTC(Coordinated Universal Time) 를 기준으로 한국은 +9
now = datetime.now(timezone(timedelta(hours=9)))

record = {
    "id": now.strftime("%Y%m%d%H%M%S%f"),
    "title": "첫 DB 메모", 
    "content": "Python에서 직접 저장",
    }
result = client.table("board").insert(record).execute()
print(result.data)