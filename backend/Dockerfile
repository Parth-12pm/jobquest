# 1 - Download & Install Python 3
FROM python:3.13.2-slim-bullseye

# 2 - Create Virtual Environment
# Create a virtual environment
RUN python -m venv /opt/venv

# Set the virtual environment as the current location
ENV PATH=/opt/venv/bin:$PATH

# Upgrade pip
RUN pip install --upgrade pip

# Set Python-related environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Setup linux OS packages
RUN apt-get update && apt-get install -y \
    # for postgres
    libpq-dev \
    # other
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Create the code directory
RUN mkdir -p /code

# Set the working directory
WORKDIR /code

# Copy the requirements file into the container
COPY requirements.txt /tmp/requirements.txt

# 3 - Install Python Packages
RUN pip install -r /tmp/requirements.txt

# Copy the project code into the container's working directory
COPY . .

# 4 - FastAPI Application
# Make the bash script executable
RUN chmod +x /code/docker-run.sh

# Expose port 8000 for FastAPI
EXPOSE 8000

# Run the FastAPI application
CMD ["/code/docker-run.sh"]