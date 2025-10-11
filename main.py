from fastapi import FastAPI
from app.routers import products, customers, orders

app = FastAPI(title="Mini-ERP Store", version ="0.1.0.")


# Routers
app.include_router(products.router, prefix="/api/products", tags=["Products"])


# Routers
app.include_router(products.router, prefix="/api/products", tags=["Products"])
app.include_router(customers.router, prefix="/api/customers", tags=["Customers"])
app.include_router(orders.router, prefix="/api/orders", tags=["Orders"])

@app.get("/health")
def health():
    return {"status": "ok"}