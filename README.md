# End-to-End DevOps CI/CD Pipeline with AWS

## Project Overview

An end-to-end DevOps project demonstrating application development,
containerization, continuous integration, continuous deployment,
cloud infrastructure provisioning and monitoring.

## Technology Stack

- Operating System: Linux (Ubuntu)
- Programming: Python, Flask
- Version Control: Git, GitHub
- CI/CD: Jenkins
- Containerization: Docker
- Cloud: AWS
- Infrastructure as Code: Terraform
- Code Quality: SonarQube
- Security Scanning: Trivy
- Monitoring: Prometheus, Grafana

## Application Endpoints

| Endpoint | Description |
|---|---|
| / | Application information |
| /health | Application health check |
| /info | Environment information |

## Local Application Execution

Install dependencies:

pip install -r application/requirements.txt

Run application:

python application/app.py

## Docker Build

docker build -t devops-cicd-demo:v1 -f docker/Dockerfile .

## Docker Run

docker run -d --name devops-cicd-demo \
-p 5001:5000 devops-cicd-demo:v1

## Project Status

Application development and Docker containerization completed.
CI/CD pipeline and AWS deployment are planned implementation stages.
