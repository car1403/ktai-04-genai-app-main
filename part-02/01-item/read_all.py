from db import get_client
from datetime import datetime, timedelta, timezone

client = get_client()


# data = [{}]
result = client.table("item").select("*").order("created_at", desc=True).execute()
kst = timezone(timedelta(hours=9))
for item in result.data:
    created_at = datetime.fromisoformat(item["created_at"])
    updated_at = datetime.fromisoformat(item["updated_at"])
    print(f"""
        id: {item['id']} \t
        name: {item['name']} \t
        price: {item['price']} \t
        rate: {item['rate']} \t
        created_at: {created_at.astimezone(kst).strftime("%Y-%m-%d %H:%M:%S")}
        updated_at: {updated_at.astimezone(kst).strftime("%Y-%m-%d %H:%M:%S")}
    """)