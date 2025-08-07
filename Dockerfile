# Use official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy dependency files first
COPY requirements.txt ./

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Default command (optional)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
