FROM python:3.10-slim

WORKDIR /app

# Install deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY intellihire/ ./intellihire/
COPY inference.py test_env.py .env.example ./

EXPOSE 8000 7860

# Run API & Gradio UI in parallel
CMD sh -c \"uvicorn intellihire.api:app --host 0.0.0.0 --port 8000 & gradio intellihire.ui.py --listen --server-port 7860\"

