
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="BankConnect Customer Service",
    description="Backend service for managing banking customers",
    version="1.0.0"
)

# Simulated customer data
customers = {
    "C001": {
        "customer_id": "C001",
        "first_name": "John",
        "last_name": "Doe",
        "email": "john.doe@example.com",
        "phone": "+27123456789"
    },
    "C002": {
        "customer_id": "C002",
        "first_name": "Jane",
        "last_name": "Smith",
        "email": "jane.smith@example.com",
        "phone": "+27987654321"
    }
}


@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "customer-service"
    }


@app.get("/api/v1/customers")
def get_customers():
    return list(customers.values())


@app.get("/api/v1/customers/{customer_id}")
def get_customer(customer_id: str):
    customer = customers.get(customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer
