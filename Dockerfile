# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=8080

# Set the working directory in the container
WORKDIR /app

# Copy only requirements.txt first to leverage Docker cache
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port that Cloud Run expects
EXPOSE 8080

# Run the web service on container startup
# Using uvicorn directly is suitable for single-container Cloud Run deployment
CMD exec uvicorn main:app --host 0.0.0.0 --port ${PORT}
