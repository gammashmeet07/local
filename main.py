from fastapi import FastAPI
from pydantic import BaseModel
from typing import Union,List
from logic import table, Add

app = FastAPI()#creating the root

# class User(BaseModel):
#     id : int = 0
#     name :str | None
#     item : str | None
#     price : int = 0 #Optional

@app.get("/")
def tableprint(number : int | None):
    return table(number)

@app.get("/operatorOverloading")
def distance(val1:int,val2:int):
    obj=Add(2,3)
    obj2=Add(val1,val2)
    answer=obj+obj2
    return answer

# @app.get("/{item}")
# def read_root(item:int):
#     return {1:"Hello World!"}

# @app.get("/items/{item_id}")
# def read_item(item_id:int | 0 , q:Union[str,None] = None):#using | operator to default value   
#     return {"item_id":item_id,"q":q}
