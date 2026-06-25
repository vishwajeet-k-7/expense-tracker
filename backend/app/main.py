from fastapi import FastAPI

app = FastAPI(
    title="Expense Tracker API",
    description="Backend API for Expense Tracker with Analytics",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Expense Tracker API is running 🚀"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }