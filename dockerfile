FROM python:3.12-slim
WORKDIR /app
COPY wheels/ wheels/
RUN pip install --no-index --find-links wheels/ flask==3.0.0
COPY requirements.txt app.py ./
