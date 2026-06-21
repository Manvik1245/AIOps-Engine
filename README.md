# AIOps Server Health & Predictive Maintenance Engine

An end-to-end AIOps platform that leverages machine learning to predict the **Remaining Useful Life (RUL)** of enterprise infrastructure servers. The system continuously simulates telemetry data, manages a structured log history in an optimized SQLite database, runs an automated pipeline to train an XGBoost predictive engine, and exposes real-time inference endpoints via FastAPI.

---

## 🏗️ System Architecture

The project is split into three decoupled data engineering layers:

1. **Data Management & Simulation (`database.py` & `simulations.py`)**: Establishes a relational SQLite schema and simulates 5 years of hardware metrics (CPU utilization, temperatures, virtual memory overhead, storage wear arrays) across various server profiles.
2. **Machine Learning Pipeline (`ml_learning.py`)**: Extracts the historical metrics matrix, executes automated multi-column categorical target encoding, applies feature scaling normalization, and trains an XGBoost Regressor model.
3. **API Inference Layer (`main.py`)**: Loads the frozen pipeline model artifact and provides automated web documentation and predictive API endpoints using FastAPI and Pydantic validation schemas.

---

## 🛠️ Technology Stack

* **Core Language:** Python 3.12+
* **Database Engine:** SQLite 3
* **Data Processing:** Pandas, NumPy
* **Machine Learning Framework:** Scikit-Learn, Category Encoders, XGBoost
* **Web API Server:** FastAPI, Pydantic, Uvicorn
