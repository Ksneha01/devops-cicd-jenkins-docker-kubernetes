# End-to-End DevOps CI/CD Pipeline Automation with Jenkins, Docker & Kubernetes

## Project Overview

An end-to-end DevOps project demonstrating automated CI/CD pipeline implementation, containerization, code quality analysis, vulnerability scanning, Kubernetes deployment, infrastructure management and application monitoring.

The project uses Jenkins to automate application validation, testing, code analysis, Docker image creation, security scanning and deployment to a local Kubernetes cluster using Helm.

Terraform is used to manage Kubernetes resources, while Prometheus and Grafana provide application monitoring and visualization.

## Architecture

**CI/CD Workflow:**

GitHub → Jenkins → Source Validation → Automated Testing → SonarQube → Docker Build → Trivy Security Scan → Kind → Helm → Kubernetes

**Monitoring Workflow:**

Application Metrics → Prometheus → Grafana

## Technology Stack

| Category | Technologies |
|---|---|
| Operating System | Ubuntu Linux |
| Programming Language | Python |
| Application Framework | Flask |
| Version Control | Git, GitHub |
| CI/CD | Jenkins |
| Containerization | Docker |
| Container Orchestration | Kubernetes |
| Local Kubernetes Cluster | Kind |
| Package Management | Helm |
| Infrastructure as Code | Terraform |
| Code Quality Analysis | SonarQube |
| Security Scanning | Trivy |
| Automated Testing | Pytest, pytest-cov |
| Monitoring | Prometheus |
| Visualization | Grafana |
| Application Metrics | Prometheus Client |
| Web Server | Gunicorn |
| Scripting | Bash |

## Project Implementation

### 1. Application Development
- Developed a Python Flask application with REST endpoints.
- Implemented application health and environment information endpoints.
- Exposed application performance and HTTP request metrics using Prometheus Client.

### 2. CI/CD Pipeline Automation
- Configured Jenkins declarative pipeline integrated with GitHub.
- Automated source validation and Python syntax checks.
- Integrated automated application testing and code coverage reporting using Pytest.
- Integrated SonarQube for static code quality analysis.
- Automated Docker image building and tagging.
- Integrated Trivy for container image vulnerability scanning.
- Automated Kubernetes deployment using Helm.
- Implemented Kubernetes rollout validation and application health checks.

### 3. Docker Containerization
- Created a Dockerfile to containerize the Flask application.
- Configured Gunicorn as the application server.
- Implemented non-root container execution.
- Built versioned Docker images through Jenkins.

### 4. Kubernetes Deployment
- Created a local Kubernetes cluster using Kind.
- Deployed the application using Helm charts.
- Configured three application replicas.
- Implemented readiness and liveness probes.
- Configured Kubernetes resource requests and limits.
- Validated application deployment through Kubernetes rollout status.

### 5. Infrastructure as Code
- Integrated Terraform with the Kubernetes provider.
- Provisioned and managed a Kubernetes ConfigMap.
- Used Terraform initialization, validation, planning and apply workflows.

### 6. Monitoring and Observability
- Exposed application HTTP request counters and response-duration histograms.
- Configured Prometheus ServiceMonitor for application metric collection.
- Deployed Prometheus monitoring using kube-prometheus-stack.
- Integrated Grafana for metric visualization.
- Created an application availability dashboard.
- Configured Prometheus alert rules for application availability and HTTP 5xx error rates.

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application information |
| `/health` | Application health check |
| `/info` | Environment information |
| `/metrics` | Prometheus application metrics |

## Kubernetes Configuration

| Configuration | Value |
|---|---|
| Cluster | devops-lab |
| Namespace | devops-demo |
| Helm Release | devops-demo |
| Application | devops-cicd-demo |
| Replicas | 3 |
| Service Type | ClusterIP |
| Service Port | 80 |
| Container Port | 5000 |

## Local Application Execution

Install dependencies:

```bash
pip install -r application/requirements.txt
```

Run the application:

```bash
python application/app.py
```

Access the application:

```text
http://localhost:5001
http://localhost:5001/health
http://localhost:5001/info
http://localhost:5001/metrics
```

## Docker Build and Execution

Build the Docker image:

```bash
docker build -t devops-cicd-demo:v1 -f docker/Dockerfile .
```

Run the container:

```bash
docker run -d \
  --name devops-cicd-demo \
  -p 5001:5000 \
  devops-cicd-demo:v1
```

Verify application health:

```bash
curl http://localhost:5001/health
```

## Kubernetes Deployment

Load the Docker image into Kind:

```bash
kind load docker-image devops-cicd-demo:v1 --name devops-lab
```

Deploy using Helm:

```bash
helm upgrade --install devops-demo ./helm/devops-demo \
  --namespace devops-demo \
  --set image.repository=devops-cicd-demo \
  --set image.tag=v1 \
  --set image.pullPolicy=IfNotPresent
```

Check deployment:

```bash
kubectl get pods -n devops-demo
kubectl get svc -n devops-demo
kubectl rollout status deployment/devops-demo -n devops-demo
```

## Monitoring Access

Prometheus:

```text
http://localhost:9091
```

Grafana:

```text
http://localhost:3001
```

These local URLs require the corresponding Kubernetes port-forward sessions to be running.

## Security and Quality

- SonarQube static code analysis integrated into Jenkins.
- Pytest automated testing and coverage reporting.
- Trivy vulnerability scanning for Docker images.
- Non-root Docker container execution.
- Kubernetes readiness and liveness probes.
- Kubernetes resource requests and limits.

## Project Execution Status

**Implemented and validated:**
- Jenkins CI/CD pipeline automation.
- Automated application testing and coverage reporting.
- SonarQube code analysis.
- Docker image build and containerization.
- Trivy image vulnerability scanning.
- Kind Kubernetes deployment using Helm.
- Three-replica application deployment.
- Terraform-based Kubernetes resource management.
- Prometheus application metrics and alert rules.
- Grafana application availability dashboard.
- Kubernetes rollout and application health validation.

## Important Implementation Scope

This project currently uses a local Kind Kubernetes cluster on Ubuntu. Terraform manages Kubernetes resources in this local environment; AWS infrastructure provisioning and cloud deployment are not part of the current implementation.

Trivy vulnerability scanning is configured in reporting-only mode. SonarQube analysis runs in Jenkins, but Quality Gate enforcement is not currently configured as a pipeline deployment gate.

## Repository

GitHub: https://github.com/Ksneha01/devops-cicd-aws-project
