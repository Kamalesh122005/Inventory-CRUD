from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Products
from database import Session,engine
import database_models
from sqlalchemy.orm import Session as ses

app=FastAPI()
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:3000"],allow_methods=["*"])
#create table
database_models.Base.metadata.create_all(bind=engine)
@app.get("/")       #get method read, ("/") is home page , app is fastapi variable ,@ is used to indiacte route
def greet():
    return "welcome"

products=[Products(id=1,name="phone",description="classy phone",price=1500,quantity=2),
          Products(id=2,name="lap",description="classy lap",price=15000,quantity=1),
          Products(id=3,name="mouse",description="classy mouse",price=150,quantity=2),
          Products(id=4,name="stove",description="classy stove",price=1000,quantity=4)]
#dependency injection
def get_db():
    db=Session()
    try:
        yield db
    finally:
        db.close()

#db
def init_db():
    db=Session()
    cnt=db.query(database_models.Products).count()
    if cnt==0:
        for product in products:
            db.add(database_models.Products(**product.model_dump()))
        db.commit()
init_db()

#get all data
@app.get("/products")       #here /products is products page 
def get_all_products(db:ses=Depends(get_db)):
    #query to get data
    db_products=db.query(database_models.Products).all()
    return db_products

#get data by id
@app.get("/products/{id}")       #{id} dynamically gets the id number for getting products
def get_products_by_id(id: int,db: ses=Depends(get_db)):    #id:int is needed inside to get the respective id's product 
    db_product=db.query(database_models.Products).filter(database_models.Products.id==id).first()
    if db_product:
        return db_product
    return "product not found"

#create data
@app.post("/create-products")     #post to create data 
def add_products(product:Products,db:ses=Depends(get_db)): # it appends data as product from Product class in models.py(opydantic for valid data)
    db.add(database_models.Products(**product.model_dump()))       #appends product to curr products
    db.commit()
    return products

#update data
@app.put("/update-products")     #put for update
def update_product(id: int, product: Products, db: ses = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(
        database_models.Products.id == id
    ).first()
    if not db_product:
        return "No product found"
    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity
    db.commit()
    db.refresh(db_product)
    return db_product


#delete data
@app.delete("/delete-products")     #delete for ddeleting data
@app.delete("/delete-products/{id}")
def delete_data(id: int, db: ses = Depends(get_db)):
    db_product = db.query(database_models.Products).filter(
        database_models.Products.id == id
    ).first()

    if db_product:
        db.delete(db_product)
        db.commit()
        return "Deleted successfully"

    return "No products found"