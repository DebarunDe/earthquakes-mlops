FROM python:latest
WORKDIR /app
COPY . /app

RUN make install
CMD ["uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"]