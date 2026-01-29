# Use official Python slim image
FROM python:3.9-slim

# Install system dependencies required for pyswisseph compilation
# build-essential contains gcc
# wget to download ephemeris files
RUN apt-get update && apt-get install -y \
    build-essential \
    wget \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    gdk-pixbuf2.0-0 \
    libffi-dev \
    shared-mime-info \
    && rm -rf /var/lib/apt/lists/*

# Create directory for Swiss Ephemeris files
RUN mkdir -p /ephe

# Download minimal set of Ephemeris files (1800 AD - 2399 AD)
# Using a reliable mirror. If these links break, replace with ftp.sweph.cc or other mirror.
WORKDIR /ephe
RUN wget https://github.com/mivion/swisseph-data/raw/master/ephe/seas_18.se1 && \
    wget https://github.com/mivion/swisseph-data/raw/master/ephe/semo_18.se1 && \
    wget https://github.com/mivion/swisseph-data/raw/master/ephe/sepl_18.se1

# Set enviroment variable so pyswisseph finds the files
ENV SE_EPHE_PATH=/ephe

# Set up the application
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copy application code
COPY . .

# Expose the port (Render sets $PORT env var, but we expose 5000 as default doc)
EXPOSE 5000

# Run with Gunicorn
# access-logfile - means stdout
# workers 4 is standard for small deployments
CMD gunicorn run:app --bind 0.0.0.0:$PORT --workers 4 --access-logfile -
