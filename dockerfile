FROM python:3.11-slim

WORKDIR /app

COPY /app /morny

RUN pip install --no-cache-dir /morny

EXPOSE 5000

CMD [ "python", "app.py" ]