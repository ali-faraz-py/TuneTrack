from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import js
    with open("runs.json", "r") as f:
        return json.load(f)