from fastapi import FastAPI
app = FastAPI()

@app.get("/cart")
def get_cart():
    return {"id": "Anton", "item": "monitor"}