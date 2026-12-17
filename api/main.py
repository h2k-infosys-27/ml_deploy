from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field

from src.predict import predict_new

app=FastAPI(title="Machine Serive Prediction API",version="1.0.1")

class MachineInput(BaseModel):
    temperature:float
    noise:float
    vibration:float
    visible_wear:str

@app.get("/")#when a client send any request execute it...it act like a welcome endpoint
def home():
    return {"MEssage":"Machine service prediction API"}

@app.get("/health")#health check endpoint--how does the infra know whether our application is responding?
def health():
    return {"status":"healthy"}

@app.post("/predict")#cleint  sends the machine readings to the servers
def predict(data:MachineInput):#here MachineInput tells what type are expected
    try:
        prediction=predict_new(temperature=data.temperature,noise=data.noise,vibration=data.vibration,visible_wear=data.visible_wear)

        return {
            "needs_servicing": int(prediction)
            
        }
    except ValueError as exc:
        raise HTTPException(status_code=422,detail=str(exc))