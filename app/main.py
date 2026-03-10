from fastapi import FastAPI

app = FastAPI(title="Dragon Theme Finder")


@app.get("/")
def read_root():
    return {"message": "Dragon Theme Finder is running!"}
