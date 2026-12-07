from fastapi import FastAPI,HTTPException
from database_test.database import get_db,init_db
from pydantic import BaseModel,Field,field_validator
from contextlib import asynccontextmanager
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield
app = FastAPI(lifespan=lifespan)
class Customer(BaseModel):
    name: str=Field(min_length=1)
    amount: float=Field(ge=0)
    @field_validator("name")
    @classmethod
    def validate_name(cls, values):
        values=values.strip()
        if not values:
            raise ValueError("Name cannot be empty")
        return values
#创建客户
@app.post("/customers",status_code=201)
def create_customer(customer: Customer):
    with get_db() as conn:
        cursor=conn.execute("INSERT INTO customers(name,amount) VALUES(?,?)",(customer.name,customer.amount))
        customer_id=cursor.lastrowid
        row=conn.execute("SELECT * FROM customers WHERE id=(?)",(customer_id,)).fetchone()
        return dict(row)
#查询所有客户
@app.get("/customers")
def get_customers():
    with get_db() as conn:
        rows=conn.execute("SELECT * FROM customers").fetchall()
        return [dict(row) for row in rows]
#查询指定用户
@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    with get_db() as conn:
        row=conn.execute("SELECT * FROM customers WHERE id=(?)",(customer_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404,detail="Customer not found")
        return dict(row)
#修改指定用户所有信息
@app.put("/customers/{customer_id}")
def update_customer(customer: Customer,customer_id: int):
    with get_db() as conn:
        cursor=conn.execute("UPDATE customers SET name=?,amount=? WHERE id=(?)",(customer.name,customer.amount,customer_id))
        if cursor.rowcount==0:
            raise HTTPException(status_code=404,detail="Customer not found")
        row=conn.execute("SELECT * FROM customers WHERE id=(?)",(customer_id,)).fetchone()
        return dict(row)
#删除指定用户
@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int):
    with get_db() as conn:
        cursor=conn.execute("DELETE FROM customers WHERE id=(?)",(customer_id,))
        if cursor.rowcount==0:
            raise HTTPException(status_code=404,detail="Customer not found")
        return {"message":"Customer deleted successfully"}
