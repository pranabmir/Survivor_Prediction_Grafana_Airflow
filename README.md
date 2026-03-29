# 🚢 Survivor Prediction System (End-to-End MLOps Project)

An end-to-end Machine Learning system that predicts passenger survival using a production-grade MLOps architecture with automated pipelines, feature store, monitoring, and data drift detection.

---

## 📌 Overview

This project simulates a real-world ML system with:

- Automated data pipelines using Airflow
- Feature storage using Redis
- Model training and inference using Scikit-learn
- Data drift detection using Evidently
- Monitoring using Prometheus and Grafana
- Containerized deployment using Docker

---

## 🏗️ Architecture
        ┌──────────────┐
        │   GCP Data   │
        └──────┬───────┘
               │
        ┌──────▼───────┐
        │   Airflow    │  (ETL Pipelines)
        └──────┬───────┘
               │
        ┌──────▼───────┐
        │   Redis      │  (Feature Store)
        └──────┬───────┘
               │
        ┌──────▼───────┐
        │   Flask App  │  (Inference API)
        └──────┬───────┘
               │
 ┌─────────────▼─────────────┐
 │  Model (Random Forest)    │
 └─────────────┬─────────────┘
               │
 ┌─────────────▼─────────────┐
 │ Drift Detection (Evidently)│
 └─────────────┬─────────────┘
               │
 ┌─────────────▼─────────────┐
 │ Prometheus + Grafana      │
 └───────────────────────────┘
 
---

## ⚙️ Tech Stack

- **Orchestration**: Apache Airflow (Astro)
- **Feature Store**: Redis
- **ML Model**: Scikit-learn (Random Forest)
- **Drift Detection**: Evidently
- **Monitoring**: Prometheus & Grafana
- **Backend**: Flask
- **Containerization**: Docker

---

## 📂 Project Structure
├── application.py # Flask app (inference + monitoring)
├── src/ # Core ML components
├── pipeline/ # Training pipeline
├── dags/ # Airflow DAGs
├── config/ # Configurations
├── templates/ # UI
├── static/ # CSS
├── artifacts/ # Model and data
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── requirements.txt


---

## 🔄 Pipeline Flow

1. **Data Ingestion**
   - Airflow DAGs fetch and process data

2. **Feature Engineering**
   - Features are transformed and stored in Redis

3. **Model Training**
   - Random Forest model is trained on historical data

4. **Prediction**
   - Flask API serves real-time predictions

5. **Drift Detection**
   - Incoming batch data is compared with historical data using Evidently

6. **Monitoring**
   - Prometheus collects metrics
   - Grafana visualizes system performance

---

## 📊 Monitoring Metrics

- Prediction count
- Drift detection count
- API performance metrics

---
