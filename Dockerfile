# Dockerfile for adk-tw-youbike

FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose port for ADK Web UI
EXPOSE 8000

# Default command: Run ADK Web UI
# Note: Ensure GOOGLE_API_KEY is passed at runtime
CMD ["adk", "web", "tw_youbike", "--port", "8000", "--host", "0.0.0.0"]
