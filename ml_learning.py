from sklearn.pipeline import Pipeline
from xgboost import XGBRegressor
from category_encoders import TargetEncoder
from sklearn.preprocessing import StandardScaler
import sqlite3
import joblib
import pandas as pd
import os

def build_learning():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(script_dir, "AIOps_log.db")
    conn= sqlite3.connect(db_path)
    df= pd.read_sql_query("SELECT * FROM AI_Record", conn )
    conn.close()
    
    if len(df)==0:
        print("Error!")
        return
    features= ["server_id","CPU_UTILIZATION","CPU_TEMP","MEMORY_USED","VIRTUAL_MEMORY","STORAGE_WEAR","SERVER_TYPE"]
    X= df[features]
    y= df["PREDICTED_TIME"]
    
    my_pipeline= Pipeline([
        ("target_encoder", TargetEncoder(cols=["server_id","SERVER_TYPE"])),
        ("scaler", StandardScaler()),
        ("xg_boost", XGBRegressor(
            n_estimators=150,
            random_state=20,
            learning_rate=0.1,
            max_depth=5,
            subsample=0.75,
            objective="reg:squarederror"
        ))
    ])
    
    my_pipeline.fit(X,y)
    model_save_path = os.path.join(script_dir, "built_pipeline.pkl")
    joblib.dump(my_pipeline, model_save_path)
    

if __name__ =="__main__":
    build_learning()