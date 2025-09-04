FROM python:3.10-slim
# Set the working directory
WORKDIR /app



COPY app.py .


RUN pip install psycopg2-binary


CMD ["python", "app.py"]

