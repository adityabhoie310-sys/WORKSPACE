FROM python:3.7-alpine
WORKDIR /code
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0
COPY . .
CMD ["flask","run"]
RUN pip install -r requirements.txt
EXPOSE 5000