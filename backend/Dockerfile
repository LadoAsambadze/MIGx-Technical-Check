FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install formatting/linting tools
RUN pip install --no-cache-dir black ruff invoke

# Copy source code
COPY ./app ./app
COPY tasks.py ./tasks.py

# Expose port
EXPOSE 8000

# Run format, lint, then start server
CMD ["sh", "-c", "invoke format && invoke lint && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"]