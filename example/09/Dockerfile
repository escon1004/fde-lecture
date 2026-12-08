# 4강 실습 06 · Task API 이미지
# GitHub Actions(deploy.yml)에서 빌드 → docker save 로 서버에 보냄 (서버는 빌드하지 않음)
FROM python:3.13-slim
LABEL app=taskapi
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
