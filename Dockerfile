# Minimal Dockerfile to reproduce the environment

FROM python:3.6-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . /app

# Create save dir
RUN mkdir -p /app/save

# Default command: run training (you can override)
CMD ["python", "main_train_model.py"]
