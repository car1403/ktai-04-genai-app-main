from fastapi import FastAPI
from pydantic import BaseModel, Field

mserver = FastAPI(title="My Title", description="Desc...")

record = dict()
item1 = {"id":"10", "name":"item01", "price":10000}
item2 = {"id":"20", "name":"item02", "price":20000}
item3 = {"id":"30", "name":"item03", "price":30000}

record[item1["id"]] = item1
record[item2["id"]] = item2
record[item3["id"]] = item3

# CRUD
# Create  POST
# Read    GET
# Update  PUT
# Delete  DELETE

# Model 
class ItemCreateModel(BaseModel):
    id: str
    name: str
    price: int

class ItemModifyModel(BaseModel):
    id: str
    name: str
    price: int    

@mserver.get("/item/get/{id}")
def get(id:str):
    """ Item Id를 입력 하면 Item을 조회 한다. """
    item = dict()
    item = record[id]
    return item

@mserver.get("/item/get_all")
def get_all():
    """ Item 전체를 조회 한다. """
    return record

@mserver.post("/item/create")
def create(item: ItemCreateModel):
    """ Item을 입력 한다. """
    record[item.id] = item
    return item

@mserver.put("/item/modify")
def modify(item: ItemModifyModel):
    """ Item을 수정 한다. """
    record[item.id] = {
        "id": item.id,
        "name": item.name,
        "price": item.price
    }
    return item


@mserver.delete("/item/remove/{id}")
def remove(id:str):
    """ Item을 삭제 한다. """
    return record.pop(id)
