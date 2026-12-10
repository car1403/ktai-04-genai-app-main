from fastapi import FastAPI

app = FastAPI(title="내가 만드는 상담 API")


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/hello")
def hello():
    return {"msg": "hello"}

@app.get("/item_list")
def item_list():
    items = list()
    items.append({"id":"100", "name":"item01", "price":10000})
    items.append({"id":"200", "name":"item02", "price":20000})
    items.append({"id":"300", "name":"item03", "price":30000})
    return items
