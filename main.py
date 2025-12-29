from fastapi import FastAPI

app = FastAPI()

@app.get("/")s
def read_root():
    return {"status": "ok"}
