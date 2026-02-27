from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return "Autocomplete"

@app.get("/autocomplete")
def get_autocomplete(q:str):
    response=requests.get("https://saragama-render.onrender.com/autocomplete",params={"q":q})
    if response.status_code==200:
        return response.json()
    return "Data not found"

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=5001, reload=True)