FROM python:3.11-slim

# Avoid writing .pyc and enable unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (matplotlib needs these libs on slim images)
RUN apt-get update && apt-get install -y --no-install-recommends \
    bash \
    build-essential \
    libfreetype6-dev \
    libpng-dev \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*


# Install Python deps first (better Docker layer caching)
COPY code/requirements.txt /app/code/requirements.txt
RUN pip install --upgrade pip && pip install -r /app/code/requirements.txt

# Copy the rest of the repo
COPY . /app

# Normalize line endings (CRLF->LF) and remove possible UTF-8 BOM
RUN sed -i 's/\r$//' scripts/reproduce_all.sh && \
    sed -i '1s/^\xEF\xBB\xBF//' scripts/reproduce_all.sh


# Default command: reproduce all
CMD ["bash", "scripts/reproduce_all.sh"]
