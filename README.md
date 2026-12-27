# Enterprise Smart Library Management Platform

A Python Flask-based Library Management Platform integrated with Jenkins CI/CD, Docker, and Kubernetes (K3s) for automated testing, containerization, and deployment.

## Project Overview

This project demonstrates an end-to-end DevOps implementation of a Library Management Platform. It automates code checkout, dependency installation, code quality checks, automated testing, Docker image creation, and Kubernetes deployment using Jenkins.

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Flask
- **Database:** SQLite
- **Version Control:** Git and GitHub
- **CI/CD:** Jenkins
- **Containerization:** Docker
- **Orchestration:** Kubernetes (K3s)
- **Testing:** Pytest
- **Code Quality:** Flake8
- **Cloud Platform:** AWS EC2
- **Operating System:** Ubuntu

## Project Structure

```text
library-management-platform/
├── app/
│   ├── routes/
│   ├── services/
│   └── __init__.py
├── database/
│   └── db.py
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
├── tests/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── Jenkinsfile
├── requirements.txt
└── run.py
```

## Application Features

- User management
- Book management
- Borrow and return operations
- REST API endpoints
- Application health monitoring

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Application health check |
| POST | `/api/users` | Create user |
| GET | `/api/users/<user_id>` | Get user details |
| GET | `/api/books` | List books |
| POST | `/api/books` | Add a book |
| POST | `/api/borrow` | Borrow a book |
| POST | `/api/return` | Return a book |

## CI/CD Pipeline

Jenkins automates the following stages:

1. SCM Checkout
2. Environment Setup & Dependencies
3. Code Linting & Syntax Gate
4. Automated Unit & Integration Tests
5. Build Docker Artifact
6. Export and Transfer Docker Image
7. Kubernetes K3s Deployment

## Testing

Automated tests are executed using Pytest.

```bash
pytest -v --cov=app tests/
```

Code quality checks are performed using Flake8.

```bash
flake8 app/ database/
```

**Latest verified test result:** 13 tests passed.

## Docker

Build the Docker image:

```bash
docker build -t library-management-platform:v1.0.0 .
```

Run the container:

```bash
docker run -d -p 5000:5000 library-management-platform:v1.0.0
```

## Kubernetes Deployment

The application is deployed on a K3s Kubernetes cluster with:

- 3 replicas
- Rolling update strategy
- Liveness and readiness probes
- NodePort service
- NodePort: `30080`

Check deployment:

```bash
sudo k3s kubectl get deployments
sudo k3s kubectl get pods
sudo k3s kubectl get services
```

## Application Health Check

```text
http://<EC2-PUBLIC-IP>:30080/api/health
```

Expected response:

```json
{
  "service": "Enterprise Smart Library Management Platform",
  "status": "UP",
  "version": "1.0.0"
}
```

## CI/CD Verification

- Jenkins Build #1: SUCCESS
- Pipeline stages: All 9 stages GREEN
- Automated tests: 13 PASSED
- Kubernetes deployment: 3/3 replicas available
- Application health check: UP

## Author
**Madhuri Jape**
