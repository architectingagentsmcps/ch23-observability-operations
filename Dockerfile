FROM python:3.12.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.lock .
RUN pip install --no-cache-dir -r requirements.lock \
    && useradd --create-home --uid 10001 learner
COPY pilot ./pilot
COPY data ./data
COPY chapter.json .
USER learner
CMD ["uvicorn", "pilot.api:app", "--host", "0.0.0.0", "--port", "8000"]
