# For hosts that run containers. Keep the data on a volume at /data, not in the container.
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY serve.py .
COPY splitit splitit
COPY starter starter
ENV HOST=0.0.0.0 SPLITIT_DATA=/data/splitit.db
CMD ["python", "serve.py"]
