FROM python:3.12.6

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY api/ ./api/
COPY src/ ./src/
COPY models/ ./models/

EXPOSE 8000

CMD ["uvicorn","api.main:app","--host","0.0.0.0","--port","8000"]

#127.0.0.1 uviconr listen from this
#localhost:8000-->it make the connection to erach uvicorn
#uviccorn-127.0.0.1:8000-->it listens only from here

#here docker publised port cannot normally reach it?
#uvicorn->0.0.0.0:8000