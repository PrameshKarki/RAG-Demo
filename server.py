from fastapi import FastAPI
from queues.worker import process_query
from client.rq_client import queue

# Instantiate the FastAPI app
app = FastAPI()


@app.get("/")
def root():
    return {"message": "Welcome the server version 1.0.0"}


@app.get("/health")
def health():
    return {"message": "OK"}

@app.post("/chat")
def query(query:str):
    job=queue.enqueue(process_query,query)
    return {"message": "Query enqueued", "job_id": job.id}

@app.get("/chat/{job_id}")
def get_chat(job_id:str):
    job=queue.fetch_job(job_id)
    if job:
        return {"message": "Query completed", "result": job.result}
    else:
        return {"message": "Query not found"}
