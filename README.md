# Enterprise Smart Library Management Platform

A full-stack Library Management Platform built using Python Flask, PostgreSQL, Docker, Kubernetes (K3s), and Jenkins CI/CD.

## Project Overview

This project demonstrates an end-to-end DevOps implementation of a Library Management System. It supports book management, member registration, borrowing, returning, loan history, and library reports.

PostgreSQL provides persistent shared data storage across three Kubernetes application replicas.

## Technologies Used

| Category | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Backend | Flask |
| Database | PostgreSQL 16 |
| Frontend | HTML, CSS, JavaScript |
| Version Control | Git and GitHub |
| CI/CD | Jenkins |
| Containerization | Docker |
| Orchestration | Kubernetes (K3s) |
| Testing | Pytest |
| Code Quality | Flake8 |
| Cloud Platform | AWS EC2 |
| Operating System | Ubuntu |

## Application Features

1. Dashboard Overview – Total Books, Members, and Active Loans.
2. Books Management – Add books and view the collection.
3. Members Management – Register members with Student and Faculty roles.
4. Borrowing Management – Borrow books, return books, and view loan history.
5. Recent Activity – Display borrowing and return events using loan timestamps.
6. Library Reports – Display total books, members, and loan statistics.
7. Application Settings – Display application and deployment information.

## Dashboard Navigation

The application provides seven independent views:

- Dashboard
- Books
- Members
- Borrowing
- Recent Activity
- Reports
- Settings

Sidebar navigation switches between views. Browser Back and Forward navigation are supported.

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Application health check |
| POST | `/api/users` | Register a member |
| GET | `/api/users` | List registered members |
| GET | `/api/users/<user_id>` | Get member details |
| GET | `/api/books` | List books |
| POST | `/api/books` | Add a book |
| POST | `/api/borrow` | Borrow a book |
| POST | `/api/return` | Return a book |
| GET | `/api/loans` | Retrieve loan history |

## Database Architecture

PostgreSQL 16 is used as the primary database.

The application maintains three main tables:

- `books` - Stores library book information.
- `users` - Stores registered member information.
- `loans` - Stores borrowing and return transactions.

Database connection settings are supplied through environment variables.

| Variable | Purpose |
|---|---|
| DB_HOST | PostgreSQL service hostname |
| DB_PORT | PostgreSQL port |
| DB_NAME | Database name |
| DB_USER | Database username |
| DB_PASSWORD | Database password |

Kubernetes configuration uses Secret references for database credentials. Credentials are not stored in this documentation.

## Docker Configuration

Application Docker image:

`library-management-platform:v1.5`

Application container port: `5000`

Docker image build:

```bash
docker build -t library-management-platform:v1.5 .

```

## Kubernetes Deployment

The application is deployed on AWS EC2 using Kubernetes (K3s).

| Component | Configuration |
|---|---|
| Application Deployment | library-deployment |
| Application Replicas | 3 |
| PostgreSQL Replicas | 1 |
| PostgreSQL Version | 16 |
| Application Port | 5000 |
| NodePort | 30080 |
| PostgreSQL Port | 5432 |
| Application Service | library-service |
| Database Service | postgres-service |

### Kubernetes Verification

Useful commands:

- `sudo kubectl get pods`
- `sudo kubectl get deployments`
- `sudo kubectl get svc`
- `sudo kubectl rollout status deployment/library-deployment`

## Jenkins CI/CD Pipeline

Jenkins automates the application delivery process through:

1. Source Code Checkout
2. Environment Setup
3. Flake8 Code Quality Check
4. Automated Pytest Execution
5. Docker Image Build
6. Docker Image Transfer
7. Kubernetes Deployment
8. Deployment Verification

### Latest Verified Builds

| Build | Result |
|---|---|
| Build #9 | SUCCESS |
| Build #10 | SUCCESS |
| Build #11 | SUCCESS |

## Testing and Code Quality

Run automated tests:

`./venv/bin/python -m pytest -v`

Run Flake8:

`./venv/bin/python -m flake8 app database tests`

### Verified Test Results

- Total Tests: 17
- Passed: 17
- Failed: 0
- Flake8: Passed
- HTML Structure Verification: Passed
- Duplicate HTML IDs: 0

## Application Access

Application URL:

http://13.201.80.116:30080/

Health Check:

http://13.201.80.116:30080/api/health

Replace the EC2 public IP if it changes.

## Final Project Verification

- Flask Application
- PostgreSQL Integration
- Books and Members Management
- Borrow and Return Operations
- Loan History
- Recent Activity
- Library Reports
- Application Settings
- Seven Independent Dashboard Views
- Browser Back and Forward Navigation
- Docker Containerization
- Kubernetes Deployment
- Jenkins CI/CD Pipeline
- Direct PostgreSQL Transaction Verification

### Final Verified Infrastructure

- Application Pods: 3/3 Running
- PostgreSQL Pod: 1/1 Running
- Application Deployment: 3/3 Available
- Pytest: 17/17 Passed
- Flake8: Passed
- Jenkins Build #11: SUCCESS

## Author

**Madhuri Jape**
