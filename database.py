import sqlite3
import os 

def database():
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(script_dir, "AIOps_log.db")
    key= sqlite3.connect(db_path)
    cursor= key.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS AI_Record(
            log_number INTEGER PRIMARY KEY AUTOINCREMENT  ,
            server_id TEXT,
            timestamp INTEGER,
            CPU_UTILIZATION REAL,
            CPU_TEMP REAL,
            MEMORY_USED REAL,
            VIRTUAL_MEMORY REAL,
            STORAGE_WEAR INTEGER,
            SERVER_TYPE STRING,
            PREDICTED_TIME REAL,
            STATUS TEXT
         )
    '''
    )
    
    key.commit()
    key.close()
    
if __name__ == "__main__":
    database()
    
    
    


    