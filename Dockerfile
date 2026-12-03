FROM python:3.12-slim
WORKDIR /app
COPY requirements.in constraints.txt ./
RUN pip install --no-cache-dir -c constraints.txt -r requirements.in
COPY alembic.ini .
COPY migrations migrations
COPY server server
CMD ["python", "-m", "uvicorn", "server.main:app", "--host", "0.0.0.0", "--port", "8000"]
