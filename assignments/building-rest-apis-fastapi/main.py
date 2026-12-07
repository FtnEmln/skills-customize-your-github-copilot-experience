from fastapi import FastAPI


app = FastAPI()

books = []


@app.get("/health")
def health_check():
    return {"status": "TODO"}
