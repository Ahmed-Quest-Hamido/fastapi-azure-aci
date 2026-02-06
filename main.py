from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_root():
    return {"Hello" : "What are you doing here?"}


@app.get("/health")
def health_check():
    return {"status" : "healthy"}