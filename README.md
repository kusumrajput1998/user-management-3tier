# 3-Tier DevOps Project – Jenkins & Kubernetes

This project demonstrates an end-to-end DevOps workflow using Docker, Jenkins, and Kubernetes.

## Architecture
- Frontend: Nginx
- Backend: Flask
- Database: MySQL (PVC)
- CI/CD: Jenkins + GitHub Webhook
- Orchestration: Kubernetes (Minikube)

## Features
- CI/CD pipeline using Jenkins
- Kubernetes deployments with rolling updates
- Self-healing and zero-downtime deployments
- Persistent storage using PVC
- Nginx reverse proxy for frontend-backend communication

## How to Run
1. Clone the repository
2. Deploy using Kubernetes manifests
3. Access frontend via NodePort / Minikube service

## Learning Outcomes
- Hands-on Kubernetes deployments
- CI/CD automation
- Real-world debugging of services, storage, and configs
