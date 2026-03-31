from fastapi import FastAPI,HTTPException
from pydantic import BaseModel


app=FastAPI()

users={ }

admins={ }

products={}

class Users(BaseModel):
    username:str
    password:str

class Admins(BaseModel):
    adminname:str
    password:str

class Products(BaseModel):
    product_name:str
    price:int
    quatity:int



@app.post('/register')
def user(user:Users):
   if not user.username or not user.password:
        raise HTTPException(status_code=400, detail="Username and password are required")
   if len(user.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters long")
   if user.username in users:
        raise HTTPException(status_code=400, detail="Username already exists")
   hashed_password = user.password
   users[user.username] = hashed_password
   return {"message": "Registration successful"}



@app.post("/admin")
def admin(admin:Admins):
     if not admin.adminname or not admin.password:
          raise HTTPException(status_code=400,detail="admin and password are requied")
     if len(admin.password)<6:
          raise HTTPException(status_code=400,detail="please enter vaild password")
     if admin.adminname in admin:
          raise HTTPException(status_code=400,detail="registered successfully")
     a_pass=admin.password
     admins[admin.adminname]=a_pass
     return{"message:admin created"}

@app.get("/login")
def login(user:Users,admin:Admins):
     if  admin.adminname in admin or user.username in users:
          raise HTTPException(status_code=201,detail="login successfully")
     else:
          raise HTTPException(status_code=404,detail="not found")
    

e_data={
    "chandru":{"soup":[20,1]}
}


@app.get("/checkout/{name}")
def checkout(name:str):
    if name not in e_data:
        return{"message":"user not found"}

    # listout of user view the product show the count
    # count=0
    # if name in user:
    #   count=+1
    #   return {
    #       "count":count,
    #       "user":users[name]
    #   }
    # return{"message":"not found"}
    return e_data


@app.post("/add product")
def add_product(product:Products):
      products[product.product_name]=product.dict()
      return products
      

    

@app.get("/view product")
def view_product(product:Products):
   return product

@app.put("/update product")
def update_product(product:Products):
      products[product.product_name]=product.dict()
      return{
           "updated the products"
      }

@app.delete("/delete the product/{name}")
def delete_product(product:Products,name:str):
    if name not in product:
     return{"message: it is not found"}
    else:
        return{"deleted the product"}
    







