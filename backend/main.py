from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()



@app.get("/runs")
def get_runs():
    with open("runs.json", "r") as f:
        return json.load(f)