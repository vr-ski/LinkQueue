from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/items/{item}")
async def (item: int):
    return {"item": f'{item}'}

@app.get("/items/{item}")
async def (item: int):
    return {"item": f'{item}'}
