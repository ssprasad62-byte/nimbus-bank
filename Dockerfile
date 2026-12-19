FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt && python init_db.py
EXPOSE 5000
CMD ["python","-c","import app;app.app.run(host='0.0.0.0',port=5000)"]
