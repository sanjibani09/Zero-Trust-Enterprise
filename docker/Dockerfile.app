# Dockerfile.app
FROM python:3.10-slim

WORKDIR /app

# Install ping and dependencies
RUN apt-get update && apt-get install -y iputils-ping net-tools && rm -rf /var/lib/apt/lists/*

# Copy all files into container
COPY .. /app

# Install dependencies
RUN pip install --no-cache-dir flask pyotp bcrypt requests

EXPOSE 5000

CMD ["python", "main.py"]
