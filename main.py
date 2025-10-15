import uvicorn
from fastapi import FastAPI

app = FastAPI(title="Rave")

@app.get("/")
async def root():
    return {"message": "test page"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)


