from pydantic import BaseModel #for validation inbuilt model, if we do we dont need constructor 

class Products(BaseModel):
    id:int
    name:str
    description:str
    price:float
    quantity:int
