# program
# calculator.py
# A simple calculator with add and subtract functions
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/add")

def add(x,y):
  return float(x)+float(y)

@app.get("/add substract")

def substract(x,y):
  return float(x)-float(y)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9321)

