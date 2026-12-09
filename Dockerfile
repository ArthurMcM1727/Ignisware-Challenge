
# Use official Ubuntu image as the base
FROM ubuntu:24.04

# Prevent interactive prompts during installation
ENV DEBIAN_FRONTEND=noninteractive

# Install Python and required system packages
# Retry if Ubuntu repositories temporarily fail
RUN set -eux; \
    for attempt in 1 2 3; do \
        if apt-get update -o Acquire::Retries=3 && \
           apt-get install -y --no-install-recommends \
               python3 \
               python3-venv \
               ca-certificates; then \
            break; \
        fi; \
        if [ "$attempt" -eq 3 ]; then \
            echo "Package installation failed after 3 attempts"; \
            exit 1; \
        fi; \
        echo "Package installation failed. Retrying..."; \
        sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

# Set application working directory
WORKDIR /app

# Copy dependency list
COPY requirements.txt .

# Create virtual environment and install dependencies
RUN python3 -m venv /opt/venv && \
    /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

# Add virtual environment to PATH
ENV PATH="/opt/venv/bin:$PATH"

# Copy application source code
COPY src/ ./src/

# Run the Python application
CMD ["python3", "src/starships.py"]

