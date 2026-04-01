from fastapi import FastAPI


app = FastAPI(title="Housing AI Backend")


@app.get("/")
def root():
    return {"message": "Housing Backend Running"}


