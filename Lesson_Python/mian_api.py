from fastapi import FastAPI

app = FastAPI()

# This is an "Endpoint" (នេះគឺជា Endpoint)
@app.get("/")
def read_root():
    return {"message": "Welcome to your Study Tracker API!"}

# This endpoint returns your data as JSON (Endpoint នេះបញ្ជូនទិន្នន័យជា JSON)
@app.get("/subjects")
def get_subjects():
    return {"subjects": ["Software Engineering", "Algorithms", "Database Design"]}