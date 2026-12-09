
FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

# Install required system packages with retry handling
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
        echo "Retrying package installation..."; \
        sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

# Create dedicated application user
RUN groupadd --system app && \
    useradd --system --gid app --create-home --home-dir /app app

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .

RUN python3 -m venv /opt/venv && \
    /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

ENV PATH="/opt/venv/bin:$PATH"

# Copy application files with correct ownership
COPY --chown=app:app src/ ./src/

# Run application without root privileges
USER app

CMD ["python3", "src/starships.py"]

