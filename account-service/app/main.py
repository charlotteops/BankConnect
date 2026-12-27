
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="BankConnect Account Service",
    description="Backend service for managing banking accounts",
    version="1.0.0"
)

# an in-mem dictionary acting as a Simulated banking data
accounts = {
    "1001": {
        "account_id": "1001",
        "account_holder": "John Doe",
        "account_type": "Savings",
        "balance": 15000.50,
        "currency": "ZAR"
    },
    "1002": {
        "account_id": "1002",
        "account_holder": "Jane Smith",
        "account_type": "Cheque",
        "balance": 25000.75,
        "currency": "ZAR"
    }
}


@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "account-service"
    }

#@app.get registers ab API HTTP GET ENDPOINT
@app.get("/api/v1/accounts/{account_id}")
def get_account(account_id: str):

    account = accounts.get(account_id)

    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    return account
