FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV CSV_FILE_PATH=data/movielist.csv

CMD ["python", "-m", "src.main"]
