from fastapi import FastAPI

app = FastAPI(title="Memo API Server")

@app.get("/health")
def health():
    """ Health Check """
    print("health 가 실행 합니다......")
    return {"status": "OK"}

@app.get("/memo/getall")
def getall():
    """ Memo 데이터 전체 조회 """
    print("Memo 데이터를 가지고 오고 있습니다.......")
    return {"result": "OK"}

@app.get("/memo/get/{id}")
def get(id:str):
    """ Memo 데이터 전체 조회 """
    print(f"{id} 데이터를 가지고 오고 있습니다.......")
    return {"result": "OK"}

@app.delete("/memo/delete/{id}")
def delete(id:str):
    """ Memo 데이터 삭제 특정 ID """
    print(f"{id} 데이터를 삭제 하고 있습니다.......")
    return {"result": "OK"}