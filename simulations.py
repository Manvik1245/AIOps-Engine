import sqlite3
import datetime
import pandas as pd
import numpy as np
import os
status=""
rul_days=0
storage_wear=0

def generated_simulated_data():
    
    all_rows=[]
    
    servers= [
        {"server_type": "stortech_compute1", "type":"compute"},
        {"server_type": "stortech_compute2", "type":"compute"},
        {"server_type": "stortech_compute3", "type":"compute"},
        {"server_type": "stortech_admin1", "type":"database"},
        {"server_type": "stortech_admin2", "type":"database"},
        {"server_type": "stortech_admin3", "type":"database"},
        {"server_type": "stortech_admin4", "type":"healthy_baseline"},
        {"server_type": "stortech_admin5", "type":"healthy_baseline"},
        {"server_type": "stortech_admin6", "type":"healthy_baseline"},
    ]
    
    total_days= 5*365
    start_time= datetime.datetime.now()- datetime.timedelta(total_days)
    start= int(start_time.timestamp())
    
    for server in servers:
        server_variance= np.random.uniform(-5.0,5.0)
        for day in range(total_days):
            current= start + (day*365*24*60*60)
            
            lifecycle= day% (4*365)
            rul_days= float(4*365- lifecycle)
            
            noise= np.random.normal(0,1.2)
            if server["type"] == "compute":
                cpu_util = min(100.0, 65.0 + server_variance + ((lifecycle / 1460) * 20) + (noise * 1.5))
                cpu_temp = min(98.0, 50.0 + server_variance + ((lifecycle / 1460) * 25) + (np.exp(day / total_days) * 2.5) + noise)
                memory_used = 12.0 + (noise * 0.4)
                virtual_memory = memory_used * 1.2 + (noise * 0.1) # Realistic VRAM overhead
                storage_wear = int((lifecycle / 1460) * 100)
                
            elif server["type"] == "database":
                cpu_util = 30.0 + server_variance + (noise * 2)
                cpu_temp = 42.0 + server_variance + ((lifecycle / 1460) * 15) + noise
                memory_used = min(32.0, 10.0 + ((lifecycle / 1460) * 15) + (noise * 0.5))
                virtual_memory = memory_used * 1.4 + (noise * 0.2)
                storage_wear = min(100, int(((lifecycle / 1460) * 100) * 1.25))
                
            else: # healthy_baseline
                cpu_util = max(5.0, 15.0 + (noise * 1.0))
                cpu_temp = 37.0 + (noise * 0.4)
                memory_used = 4.0 + (noise * 0.1)
                virtual_memory = 4.5 + (noise * 0.05)
                rul_days = float(4 * 365)
                storage_wear = 0 # Baseline servers show no wear
                
            if rul_days <= 50:
                status= "CRITICAL"
            elif rul_days<= 110:
                status="WARNING "
            else:
                status= "HEALTHY"
            all_rows.append([
                server["server_type"],  # 1. server_id (string name)
                current,           # 2. timestamp (integer epoch)
                round(cpu_util, 2),     # 3. CPU_UTILIZATION (real)
                round(cpu_temp, 2),     # 4. CPU_TEMP (real)
                round(memory_used, 2),  # 5. MEMORY_USED (real)
                round(virtual_memory, 2),# 6. VIRTUAL_MEMORY (real)
                storage_wear,           # 7. STORAGE_WEAR (integer)
                server["type"],      # 8. SERVER_TYPE (integer mapping 0, 1, 2)
                round(rul_days, 2),# 9. PREDICTED_TIME (real target variable)
                status                  # 10. STATUS (text label)
            ])
    columns = columns = [
    "server_id", "timestamp", "CPU_UTILIZATION", "CPU_TEMP", 
    "MEMORY_USED", "VIRTUAL_MEMORY", "STORAGE_WEAR", "SERVER_TYPE", 
    "PREDICTED_TIME", "STATUS"]
    
    df = pd.DataFrame(all_rows, columns=columns)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(script_dir, "AIOps_log.db")
    conn = sqlite3.connect(db_path)
    df.to_sql("AI_Record", conn, if_exists="replace", index=False)
    conn.close()
    print("Done!")
    
if __name__=="__main__":
    generated_simulated_data()
    
    
    
                
                
                
            
    
    
    