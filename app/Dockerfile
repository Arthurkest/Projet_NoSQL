FROM python:3.12-slim
WORKDIR /app
RUN pip install flask pymongo redis
COPY . .
CMD ["python", "evenements.py"]
