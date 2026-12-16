FROM python:3.13-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
COPY requirements-cloud.txt .
RUN pip install --no-cache-dir --only-binary=:all: -r requirements-cloud.txt && useradd --create-home --uid 10001 webapp
COPY app ./app
COPY ml ./ml
COPY scripts ./scripts
COPY research_assets ./research_assets
COPY cloud_research.py cloud_start.py ./
RUN chmod -R go-w /app
EXPOSE 8080
CMD ["python","cloud_start.py"]
