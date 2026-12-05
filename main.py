from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello,World"}

@app.post("/")
def Create_root(data: dict):
    return {"recived": data}


