from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import joblib
import pandas as pd
import uvicorn


app= FastAPI(title="AIOps Engine ", version= "1.0.0")

script_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(script_dir, "built_pipeline.pkl")

if os.path.exists(db_path):
    model= joblib.load(db_path)
    print("Prediction loading")
else:
    raise FileNotFoundError("Model cannot be loaded!!")


class Server(BaseModel):
    server_id: str
    CPU_UTILIZATION: float
    CPU_TEMP: float
    MEMORY_USED: float
    VIRTUAL_MEMORY: float
    STORAGE_WEAR: int
    SERVER_TYPE: str
    
@app.get("/")
    
def main():
    return{"status":"healthy", "message":"AI Ops Engine is working properly!!"}
    
    
@app.post("/predict")
def predict(data:Server):
        try:
            input_data= pd.DataFrame([{"server_id": data.server_id,
            "CPU_UTILIZATION": data.CPU_UTILIZATION,
            "CPU_TEMP": data.CPU_TEMP,
            "MEMORY_USED": data.MEMORY_USED,
            "VIRTUAL_MEMORY": data.VIRTUAL_MEMORY,
            "STORAGE_WEAR": data.STORAGE_WEAR,
            "SERVER_TYPE": data.SERVER_TYPE}])
        
            predicted= model.predict(input_data)
            rul_days= float(predicted[0])
            if rul_days <= 50:
                status= "CRITICAL"
            elif rul_days<= 110:
                status="WARNING "
            else:
                status= "HEALTHY"
            
            return{"Remaining usable life": round(rul_days,2), "STATUS": status}
        
        except:
            raise HTTPException()

if __name__== "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload= True)
    


