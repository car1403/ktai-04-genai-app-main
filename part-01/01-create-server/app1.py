from fastapi import FastAPI

mserver = FastAPI(title="My Title", description="Desc...")

record = dict()
item1 = {"id":"10", "name":"item01", "price":10000}
item2 = {"id":"20", "name":"item02", "price":20000}
item3 = {"id":"30", "name":"item03", "price":30000}

record[item1["id"]] = item1
record[item2["id"]] = item2
record[item3["id"]] = item3

# Path Parameter
# /item/get/id01
@mserver.get("/item/get/{item_id}")
def item_get(item_id:str):
    item = record[item_id]
    return item