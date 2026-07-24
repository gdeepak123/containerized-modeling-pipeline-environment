FROM python:3.11-slim AS base
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM base AS runtime
COPY . .
ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python", "src/run_scenario.py"]
CMD ["--config", "config/scenario.yaml"]
