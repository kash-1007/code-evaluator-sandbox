FROM python:3.11-slim

WORKDIR /sandbox

COPY . .

CMD ["python","runner.py"]
#CMD ["timeout","5","python","runner.py"]