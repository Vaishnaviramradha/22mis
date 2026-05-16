
# AI-Driven Cloud Capacity Forecasting and Auto-Scaler (Prototype)

This project demonstrates a **predictive auto-scaling system** using:
- Spring Boot application
- Docker containerization
- Kubernetes deployment
- Prometheus-style metrics simulation
- Python forecasting model
- Kubernetes scaling script

The system simulates collecting metrics, predicting workload, and scaling pods.

## Project Structure

```
autoscaler-project
 ├── app
 │   ├── pom.xml
 │   └── src/main/java/com/example/demo/DemoApplication.java
 ├── docker
 │   └── Dockerfile
 ├── k8s
 │   └── deployment.yaml
 ├── predictor
 │   ├── forecast.py
 │   ├── scaler.py
 │   ├── metrics_sample.csv
 │   └── requirements.txt
 └── README.md
```

## Requirements

Install:

- Java 17
- Maven
- Docker
- Kubernetes (Minikube recommended)
- Python 3.9+

## Step 1: Run Spring Boot Application

```
cd app
mvn clean package
java -jar target/demo-0.0.1-SNAPSHOT.jar
```

Test:

```
http://localhost:8080
```

## Step 2: Build Docker Container

```
cd docker
docker build -t autoscale-app .
```

## Step 3: Deploy to Kubernetes

```
kubectl apply -f k8s/deployment.yaml
```

Check pods:

```
kubectl get pods
```

## Step 4: Install Python Dependencies

```
cd predictor
pip install -r requirements.txt
```

## Step 5: Run Forecasting Model

```
python forecast.py
```

This predicts workload based on historical metrics.

## Step 6: Run Auto-Scaler

```
python scaler.py
```

This script will simulate scaling based on predicted load.

## Project Workflow

User Traffic
↓
Application Pods
↓
Metrics Collection
↓
Prediction Model
↓
Decision Engine
↓
Kubernetes Scaling

