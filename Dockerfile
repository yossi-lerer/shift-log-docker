# change the image start from
FROM python:3.12-slim
# copy to app 
COPY ./app ./app/app
WORKDIR /app
COPY requirements.txt requirements.txt
EXPOSE 8000
RUN ["pip", "install", "-r", "requirements.txt"]
# chanche to list and add a host arg
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
