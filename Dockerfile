FROM python:3.11-slim

WORKDIR /app

# Install deps first to leverage Docker layer caching
COPY app/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy the app
COPY app /app

# Non-sensitive config via env vars
ENV PORT=8080
EXPOSE 8080

# Run as non-root (good baseline hardening)
RUN useradd -m appuser
USER appuser

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]