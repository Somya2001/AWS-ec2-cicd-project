FROM python:3.11-alpine

# Install system dependencies for psutil
RUN apk add --no-cache gcc musl-dev linux-headers

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Add build time as environment variable
ARG DEPLOY_TIME
ENV DEPLOY_TIME=$DEPLOY_TIME

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]