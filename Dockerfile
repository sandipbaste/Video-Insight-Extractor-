FROM python:3.11-slim

# Install system dependencies (FFmpeg etc.)
RUN apt-get update && apt-get install -y ffmpeg

RUN python -m pip install --upgrade pip

# Set workdir
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Start FastAPI (backend entrypoint = chanlit_app.py)
# CMD ["uvicorn", "chanlit_app:app", "--host", "0.0.0.0", "--port", "8000"]
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]