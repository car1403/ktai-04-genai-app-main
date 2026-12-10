from pydantic import BaseModel

class MemoCreateModel(BaseModel):
    title:str
    content:str