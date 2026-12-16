FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
COPY requirements-cloud.txt .
RUN pip install --no-cache-dir --only-binary=:all: -r requirements-cloud.txt && useradd --create-home --uid 10001 webapp
COPY app ./app
COPY ml ./ml
COPY cloud_demo.py .
USER webapp
EXPOSE 8080
CMD ["sh","-c","exec gunicorn --bind 0.0.0.0:${PORT:-8080} --workers 1 --threads 4 --timeout 120 --access-logfile - cloud_demo:app"]
