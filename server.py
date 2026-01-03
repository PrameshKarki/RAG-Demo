from fastapi import FastAPI

# Instantiate the FastAPI app
app = FastAPI()


@app.get("/")
def root():
    return {"message": "Welcome the server version 1.0.0"}


@app.get("/health")
def health():
    return {"message": "OK"}
