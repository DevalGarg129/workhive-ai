# WorkHive AI 🚀

### AI-Powered Job Recommendation System

WorkHive AI is a machine-learning-powered job recommendation API designed to help users discover relevant job opportunities based on their profile and skills.

The project combines machine learning, Python backend development, REST API design, Docker containerization, and AWS cloud deployment to demonstrate how an ML application can move from local development to a cloud-hosted environment.

The application exposes its functionality through a FastAPI backend and uses a containerized deployment workflow with Amazon Elastic Container Registry (ECR) and Amazon EC2.

---

## 📌 Table of Contents

1. [Project Overview](#-project-overview)
2. [Problem Statement](#-problem-statement)
3. [Objectives](#-objectives)
4. [Key Features](#-key-features)
5. [Technology Stack](#-technology-stack)
6. [System Architecture](#-system-architecture)
7. [Machine Learning Workflow](#-machine-learning-workflow)
8. [Backend Architecture](#-backend-architecture)
9. [Docker Implementation](#-docker-implementation)
10. [AWS Cloud Deployment](#-aws-cloud-deployment)
11. [Networking Concepts](#-networking-concepts)
12. [Local Setup](#-local-setup)
13. [Docker Setup](#-docker-setup)
14. [API Endpoints](#-api-endpoints)
15. [Testing](#-testing)
16. [Challenges and Solutions](#-challenges-and-solutions)
17. [Deployment Status](#-deployment-status)
18. [Future Improvements](#-future-improvements)
19. [Learning Outcomes](#-learning-outcomes)

---

## 🌟 Project Overview

Finding relevant job opportunities can be difficult when candidates have different skills, qualifications, and interests.

WorkHive AI aims to simplify this process using machine learning.

The application provides a backend API that processes job recommendation requests and uses a trained machine learning pipeline to generate relevant recommendations.

The project also demonstrates an end-to-end deployment workflow:

- Develop and test the ML application locally.
- Build a REST API using FastAPI.
- Package the application using Docker.
- Build and tag a Docker image.
- Push the image to Amazon ECR.
- Launch an Amazon EC2 instance.
- Pull the image from ECR.
- Run the container on EC2.
- Verify application health inside the cloud environment.

## 🎯 Problem Statement

Traditional job searching often requires candidates to manually browse through large numbers of opportunities.

This creates several problems:

- Difficulty finding relevant opportunities.
- Time-consuming job discovery.
- Mismatch between candidate skills and job requirements.
- Lack of automated recommendation workflows.

WorkHive AI addresses this problem by providing an API-based machine learning recommendation system.

## 🎯 Objectives

- Build a machine-learning-powered job recommendation application.
- Expose ML functionality through REST APIs.
- Separate application dependencies from the host machine.
- Containerize the application using Docker.
- Store and distribute Docker images using Amazon ECR.
- Deploy the application on Amazon EC2.
- Implement container health monitoring.
- Understand cloud infrastructure, networking, and deployment troubleshooting.

## ✨ Key Features

- Machine-learning-based job recommendation API.
- FastAPI backend.
- Structured API responses.
- Containerized application deployment.
- Docker image versioning.
- Amazon ECR image storage.
- Amazon EC2 hosting.
- Container restart policy.
- Docker health checks.
- Automated testing using pytest.

---

## 🛠 Technology Stack

| Category                | Technology                    |
| ----------------------- | ----------------------------- |
| Programming Language    | Python                        |
| Backend Framework       | FastAPI                       |
| Machine Learning        | Scikit-learn                  |
| Data Processing         | Pandas                        |
| Data Visualization      | Matplotlib                    |
| API Server              | Uvicorn                       |
| Testing                 | Pytest                        |
| Containerization        | Docker                        |
| Container Registry      | Amazon ECR                    |
| Cloud Compute           | Amazon EC2                    |
| Cloud Infrastructure    | AWS VPC                       |
| Networking              | TCP/IP, HTTP, Security Groups |
| Operating System        | Amazon Linux 2023             |
| Development Environment | Fedora Linux                  |

---

## 🏗 System Architecture

### High-level architecture

```text
              USER / API CLIENT
                     |
                     |
                  HTTP
                     |
                     v
             FASTAPI APPLICATION
                     |
                     v
             REQUEST PROCESSING
                     |
                     v
             ML RECOMMENDATION
                  PIPELINE
                     |
                     v
             RECOMMENDATION
                  RESPONSE


             DEPLOYMENT PIPELINE
                     |
                     v
              DOCKER BUILD
                     |
                     v
              DOCKER IMAGE
                     |
                     v
             AMAZON ECR
                     |
                     v
              AMAZON EC2
                     |
                     v
             DOCKER CONTAINER
                     |
                     v
             FASTAPI ON PORT 8000
```

### AWS architecture

```text
                    AWS CLOUD
                        |
                        v
                 AWS REGION
                  ap-south-1
                        |
                        v
                       VPC
                        |
                        v
                    SUBNET
                        |
                        v
                 INTERNET GATEWAY
                        |
                        v
                    EC2 INSTANCE
                        |
                        v
                    DOCKER
                        |
                        v
                 WORKHIVE API
                    :8000

       DOCKER IMAGE DELIVERY:

       LOCAL MACHINE
             |
             v
        DOCKER BUILD
             |
             v
        AMAZON ECR
             |
             v
       EC2 PULL IMAGE
             |
             v
       RUN CONTAINER
```

---

## 🤖 Machine Learning Workflow

The machine learning component is responsible for generating job recommendations.

The general workflow is:

1. Prepare and process the input data.
2. Transform the input into the format expected by the model.
3. Load the trained model and associated preprocessing artifacts.
4. Process incoming recommendation requests.
5. Generate predictions or recommendations.
6. Return the results through the FastAPI endpoint.

### Machine learning technologies

**Scikit-learn**

Used for the machine learning pipeline and model-related processing.

**Pandas**

Used for structured data manipulation and preprocessing.

**Model artifacts**

The trained model and any required preprocessing artifacts must be available to the application at runtime.

> The exact model algorithm, training dataset, feature list, and evaluation metrics should be documented from the actual training code and model artifacts rather than assumed.

---

## ⚙ Backend Architecture

The backend is developed using FastAPI.

FastAPI provides:

- REST API development.
- Request validation.
- JSON response handling.
- Automatic API documentation.
- Integration with Python machine learning libraries.
- ASGI application serving through Uvicorn.

### Request-response lifecycle

```text
Client Request
      |
      v
FastAPI Endpoint
      |
      v
Input Validation
      |
      v
Data Preprocessing
      |
      v
ML Recommendation Pipeline
      |
      v
Prediction / Recommendation
      |
      v
JSON Response
```

The backend listens on port `8000` inside the Docker container.

---

## 🐳 Docker Implementation

Docker was used to package WorkHive AI into a portable container.

### Why Docker?

Without containerization, deploying an ML application can create dependency and environment compatibility problems.

For example:

- Different Python versions.
- Missing Python packages.
- Different system dependencies.
- Differences between local and cloud environments.

Docker solves much of this by packaging the application and its runtime dependencies into an image.

### Docker concepts used

#### 1. Dockerfile

A Dockerfile defines how the application image is built.

It describes the base image, dependencies, application files, and startup command.

#### 2. Docker Image

A Docker image is the packaged application template.

We built and tagged the WorkHive AI image as:

`workhive-ai:v2`

#### 3. Docker Container

A container is a running instance of the image.

Our EC2 instance runs the container named:

`workhive-api`

#### 4. Port Mapping

We mapped port 8000 on the EC2 host to port 8000 inside the container.

```bash
-p 8000:8000
```

This allows traffic reaching the host's port 8000 to be forwarded to the application inside the container.

#### 5. Restart Policy

We used:

```bash
--restart unless-stopped
```

This instructs Docker to restart the container after an unexpected stop or Docker daemon restart, unless it has been explicitly stopped.

#### 6. Health Checks

Docker health checks monitor whether the application is responding.

Our container reached the `healthy` state.

#### 7. Container Logs

We used Docker logs to investigate application startup and runtime behavior.

```bash
sudo docker logs --tail 50 workhive-api
```

### Important Docker commands

```bash
# Build image
docker build -t workhive-ai:v2 .

# View images
docker images

# Run container
docker run -d \
  --name workhive-api \
  -p 8000:8000 \
  workhive-ai:v2

# List running containers
docker ps

# View logs
docker logs workhive-api

# Stop container
docker stop workhive-api

# Remove container
docker rm workhive-api
```

---

## ☁ AWS Cloud Deployment

We deployed WorkHive AI using Amazon EC2 and Amazon ECR.

### AWS services used

| AWS Service      | Purpose                               |
| ---------------- | ------------------------------------- |
| Amazon EC2       | Cloud virtual machine hosting the API |
| Amazon ECR       | Private Docker image registry         |
| AWS IAM          | Identity and access management        |
| Amazon VPC       | Isolated virtual network              |
| Internet Gateway | Internet connectivity for the VPC     |
| Security Groups  | Instance-level virtual firewall       |

### Deployment configuration

| Configuration    | Value               |
| ---------------- | ------------------- |
| AWS Region       | ap-south-1 (Mumbai) |
| EC2 Instance     | i-0e2fc8be95896256b |
| Instance Type    | t3.micro            |
| Operating System | Amazon Linux 2023   |
| Public IP        | 13.203.195.95       |
| Private IP       | 172.31.5.202        |
| Application Port | 8000                |
| Container Name   | workhive-api        |
| Docker Image     | workhive-ai:v2      |
| ECR Repository   | workhive-ai         |

### Step 1: Build the Docker image

The application was packaged locally using Docker.

```bash
docker build -t workhive-ai:v2 .
```

### Step 2: Authenticate with Amazon ECR

```bash
aws ecr get-login-password \
  --region ap-south-1 | \
docker login \
  --username AWS \
  --password-stdin \
  064318812222.dkr.ecr.ap-south-1.amazonaws.com
```

### Step 3: Tag the image

```bash
docker tag workhive-ai:v2 \
064318812222.dkr.ecr.ap-south-1.amazonaws.com/workhive-ai:v2
```

### Step 4: Push the image to ECR

```bash
docker push \
064318812222.dkr.ecr.ap-south-1.amazonaws.com/workhive-ai:v2
```

### Step 5: Connect to EC2

```bash
ssh -i ~/Downloads/"workhive-ai-key (1).pem" \
ec2-user@13.203.195.95
```

### Step 6: Authenticate EC2 with ECR

The EC2 instance uses an IAM instance profile with the `WorkHiveEC2ECRRole` role.

The role has ECR read access.

```bash
aws ecr get-login-password \
  --region ap-south-1 | \
sudo docker login \
  --username AWS \
  --password-stdin \
  064318812222.dkr.ecr.ap-south-1.amazonaws.com
```

### Step 7: Pull the Docker image

```bash
sudo docker pull \
064318812222.dkr.ecr.ap-south-1.amazonaws.com/workhive-ai:v2
```

### Step 8: Run the application

```bash
sudo docker run -d \
  --name workhive-api \
  --restart unless-stopped \
  -p 8000:8000 \
  064318812222.dkr.ecr.ap-south-1.amazonaws.com/workhive-ai:v2
```

### Step 9: Verify the deployment

```bash
sudo docker ps
```

Check application logs:

```bash
sudo docker logs --tail 50 workhive-api
```

Check application health from inside EC2:

```bash
curl -i http://localhost:8000/health
```

Expected response:

```json
{
  "status": "healthy"
}
```

---

## 🌐 Networking Concepts

Understanding networking was essential when making the application accessible through an EC2 instance.

### 1. IP Addresses

We worked with two types of IP addresses.

**Private IP**

`172.31.5.202`

Used for communication within the AWS VPC.

**Public IP**

`13.203.195.95`

Used to reach the EC2 instance from outside the VPC.

### 2. Ports

A port identifies a particular network service.

Our application uses:

`8000`

The Docker port mapping is:

```text
EC2 Host Port: 8000
       |
       v
Container Port: 8000
       |
       v
FastAPI / Uvicorn
```

### 3. TCP/IP

The API uses HTTP communication over TCP.

TCP provides reliable, ordered delivery of data between communicating systems.

### 4. Security Groups

Security Groups act as virtual firewalls for EC2 instances.

We configured:

| Port | Protocol | Purpose        |
| ---- | -------- | -------------- |
| 22   | TCP      | SSH access     |
| 8000 | TCP      | FastAPI access |

The application port rule was restricted to the developer's public IP address rather than being opened to everyone.

### 5. VPC

A Virtual Private Cloud provides an isolated networking environment within AWS.

Our EC2 instance runs inside a VPC and subnet.

### 6. Internet Gateway

An Internet Gateway allows communication between resources in a VPC and the public internet when routing and security rules permit it.

### 7. Route Tables

The subnet uses the VPC's main route table.

The default route is:

```text
0.0.0.0/0 -> Internet Gateway
```

This provides a route for internet-bound traffic.

### 8. Network ACL

Network ACLs operate at the subnet level.

We verified that the associated ACL allows inbound and outbound traffic.

### 9. Docker Networking

Docker publishes the container's application port on the EC2 host.

```text
External Client
      |
      v
EC2 Public IP:8000
      |
      v
Docker Port Mapping
      |
      v
Container:8000
      |
      v
FastAPI
```

---

## 💻 Local Setup

### Prerequisites

- Python
- pip
- Git
- Docker (optional for local container execution)

### Clone the repository

```bash
git clone https://github.com/DevalGarg129/workhive-ai.git

cd workhive-ai
```

### Create a virtual environment

```bash
python -m venv venv
```

Activate it on Linux:

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

Use the actual FastAPI application module configured in the repository.

Run the API from the repository root:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Create a dataset visualization

Generate a PNG with job-category counts, median salaries, experience vs. salary,
and the most common skills:

```bash
python -m ml.visualize
```

The image is saved to `outputs/job_market_overview.png` by default. Override the
dataset or output location with `--data` and `--output`.

Open:

```text
http://localhost:8000
```

FastAPI documentation:

```text
http://localhost:8000/docs
```

---

## 🔌 API Endpoints

| Endpoint                | Method         | Purpose                      |
| ----------------------- | -------------- | ---------------------------- |
| `/`                     | GET            | Root endpoint                |
| `/health`               | GET            | Application health check     |
| Recommendation endpoint | As implemented | Generate job recommendations |

### Health check

Request:

```http
GET /health
```

Response:

```json
{
  "status": "healthy"
}
```

The exact recommendation endpoint, request schema, and response schema should be documented from the current API implementation.

---

## 🧪 Testing

We used pytest to validate the application.

Run:

```bash
python -m pytest -v
```

### Local test result

**4 tests passed**, with 1 warning in the recorded test run.

Testing helped verify application behavior before cloud deployment.

We also performed deployment-level checks:

- Docker image build.
- ECR image push.
- EC2 image pull.
- Container startup.
- Docker health status.
- Internal API health endpoint.

---

## 🚧 Challenges and Solutions

### 1. Python Dependency Compatibility

**Challenge:** ML applications depend on several libraries, and mismatched environments can cause installation and runtime errors.

**Solution:** We used a dedicated Python environment during development and packaged dependencies with Docker.

### 2. Docker Image Deployment

**Challenge:** The locally built Docker image was not automatically available on the EC2 instance.

**Solution:** We created an ECR repository, authenticated with AWS, tagged the image, pushed it to ECR, and pulled it from EC2.

### 3. AWS IAM Permissions

**Challenge:** The EC2 instance needed permission to access the private ECR repository.

**Solution:** We attached an IAM instance profile using the `WorkHiveEC2ECRRole` role with ECR read permissions.

This avoided the need to manually place long-lived AWS access keys on the EC2 machine.

### 4. SSH Authentication

**Challenge:** Initially, the wrong PEM key file was used.

**Solution:** We identified and used the correct key:

```text
workhive-ai-key (1).pem
```

This allowed SSH access to the EC2 instance.

### 5. Container Port Mapping

**Challenge:** The application was running inside a Docker container, so the EC2 host needed to expose the correct application port.

**Solution:** We used:

```bash
-p 8000:8000
```

This mapped the EC2 host's port 8000 to the container's port 8000.

### 6. Docker Container Health

**Challenge:** Starting a container does not necessarily mean the application is functioning correctly.

**Solution:** We checked Docker's health status, application logs, listening ports, and the internal `/health` endpoint.

### 7. External Network Connectivity

**Challenge:** The API responded successfully from inside EC2, but external requests to the public IP on port 8000 timed out.

**Investigation performed:**

- Verified the EC2 public IP association.
- Verified the attached Security Group.
- Added an inbound TCP 8000 rule restricted to the developer's public IP.
- Verified the VPC route table.
- Verified the Internet Gateway attachment.
- Verified the Network ACL.
- Verified that Docker was listening on `0.0.0.0:8000`.

**Result:** Internal application health was confirmed, but public connectivity remained unverified.

This was an infrastructure troubleshooting issue, not evidence of a machine learning model failure.

---

## 📊 Deployment Status

The WorkHive AI application was successfully built, containerized, pushed to ECR, and started on EC2.

| Component                  | Status           |
| -------------------------- | ---------------- |
| ML application             | Implemented      |
| FastAPI backend            | Running          |
| Docker image               | Built            |
| ECR image push             | Successful       |
| EC2 instance               | Running          |
| IAM instance role          | Configured       |
| ECR image pull             | Successful       |
| Docker container           | Healthy          |
| Internal health endpoint   | HTTP 200         |
| External public API access | Not yet verified |

**Important:** The application is running inside the AWS EC2 environment. Successful access from an external client on port 8000 has not yet been confirmed.

---

## 🔮 Future Improvements

- Build a frontend using React.
- Add user authentication and authorization.
- Add persistent storage for user profiles and recommendation history.
- Improve recommendation quality through additional features and model evaluation.
- Add structured logging and centralized monitoring.
- Configure HTTPS using a domain name and reverse proxy.
- Set up automated CI/CD with GitHub Actions.
- Add automated Docker image publishing.
- Introduce infrastructure as code using Terraform.
- Add deployment monitoring and alerting.
- Explore Kubernetes for container orchestration.
- Add load testing and performance benchmarking.

---

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

**Machine Learning**

- Integrating a trained ML pipeline into a backend application.
- Processing structured data.
- Serving model functionality through an API.

**Backend Development**

- REST API development with FastAPI.
- Request and response handling.
- Running applications with Uvicorn.
- Automated testing with pytest.

**Docker and DevOps**

- Dockerfiles and image creation.
- Containers and port mapping.
- Restart policies and health checks.
- Container logs and troubleshooting.
- Image tagging and versioning.

**AWS and Cloud Computing**

- EC2 provisioning and SSH access.
- ECR repository management.
- IAM roles and instance profiles.
- VPCs, subnets, Internet Gateways, and route tables.
- Security Groups and Network ACLs.

**Networking**

- Public and private IP addresses.
- TCP/IP and HTTP.
- Port mapping.
- Firewall configuration.
- Diagnosing internal versus external connectivity.

---

## 👨‍💻 Author

**Deval Garg**

GitHub: [DevalGarg129](https://github.com/DevalGarg129)

Project: [WorkHive AI](https://github.com/DevalGarg129/workhive-ai)

---

## ⭐ Support

If you find this project useful, consider giving the repository a star!

WorkHive AI demonstrates the journey of taking a machine learning application from local development to a containerized AWS cloud deployment.

# workhive-ai
