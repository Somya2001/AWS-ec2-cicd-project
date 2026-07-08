# AWS EC2 CI/CD Project

## Stack
- **App**: Python Flask
- **Container**: Docker
- **Registry**: AWS ECR
- **Server**: AWS EC2 (t3.micro)
- **CI/CD**: GitHub Actions

## Architecture
GitHub Push → GitHub Actions → Build Docker Image → Push to ECR → Deploy to EC2

## How it works
1. Push code to main branch
2. GitHub Actions builds Docker image
3. Image pushed to AWS ECR
4. EC2 pulls image and runs container
5. App accessible via EC2 public IP