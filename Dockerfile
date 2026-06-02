FROM python:3.11-alpine

ENV PYTHONUNBUFFERED 1
RUN apk add --no-cache mariadb-connector-c-dev gcc musl-dev
RUN apk add --no-cache libffi-dev
RUN apk add --no-cache \
    libxml2-dev \
    libxslt-dev \
    python3-dev \
    gcc \
    musl-dev \
    libffi-dev \
    mariadb-connector-c-dev
RUN mkdir /app
WORKDIR /app

COPY requirements.txt /app/

RUN pip install -r requirements.txt
RUN pip install gunicorn
# RUN pip install mysqlclient
# RUN pip install pymysql

COPY . /app/