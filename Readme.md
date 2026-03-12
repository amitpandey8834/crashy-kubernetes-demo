# Crashy Kubernetes Demo

A small project demonstrating Kubernetes pod lifecycle, rolling updates, and service load balancing using a simple Flask application.

## Project Overview

This project was built while learning Kubernetes fundamentals. It demonstrates how Kubernetes manages containers, restarts crashed applications, performs rolling updates, and routes traffic through services.

## Tech Stack

- Python (Flask)
- Docker
- Kubernetes
- Minikube
- kubectl

## Features Demonstrated

- Containerized Flask application
- Kubernetes Deployment with multiple replicas
- Kubernetes Service (NodePort)
- Load balancing across pods
- Rolling updates
- Pod restart on crash
- Service-based networking

## Project Structure


crashy-k8s-project
│
├── app
│ ├── app.py
│ └── requirements.txt

├── Dockerfile

├── k8s
│ ├── deployment.yaml
│ └── service.yaml

└── README.md


## Running the Project

### Build Docker Image


docker build -t crashy-app:v1 .


### Load Image into Minikube


minikube image load crashy-app:v1


### Deploy to Kubernetes


kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml


### Access the Application


minikube service crashy-service


Then open the provided URL or test with curl.

## Testing Crash Behavior

The application exposes a crash endpoint:


/crash


Example:


curl http://localhost
:<port>/crash


This simulates a container crash so Kubernetes restart behavior can be observed.

## Learning Goals

This project was created as part of a Kubernetes learning roadmap covering:

- Pod lifecycle
- Deployments
- Services
- Rolling updates
- Kubernetes self-healing

## Future Improvements

- Liveness and readiness probes
- Resource limits
- Ingress configuration
- Horizontal Pod Autoscaler