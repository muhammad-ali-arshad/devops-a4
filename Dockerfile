FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask gunicorn pymysql
COPY app.py RESPONSE_DELAY ./
EXPOSE 5000
CMD ["gunicorn", "-w", "2", "--threads", "16", "-b", "0.0.0.0:5000", "app:app"]
