#!/bin/sh
# 4강 실습 06 · 서버에서 실행되는 배포 스크립트 (deploy.yml 이 ssh 로 실행)
# 받는 파일: /tmp/taskapi-image.tar.gz · /tmp/taskapi-compose.yml
set -eu
D=/opt/taskapi
mkdir -p "$D"
cp /tmp/taskapi-compose.yml "$D/docker-compose.yml"
cd "$D"
touch .env                                  # 서버 전용 설정 (APP_PORT 등) · 저장소에는 없음

# 1) 이미지 불러오기 → 2) 컨테이너 교체
gunzip -c /tmp/taskapi-image.tar.gz | docker load
APP_VERSION="${APP_VERSION:-dev}" docker compose up -d --no-build --remove-orphans
docker image prune -f --filter label=app=taskapi >/dev/null || true
rm -f /tmp/taskapi-image.tar.gz /tmp/taskapi-compose.yml /tmp/taskapi-remote-deploy.sh

# 3) 컨테이너 안에서 헬스 체크 (최대 60초)
for i in $(seq 1 20); do
  if docker compose exec -T api python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/api/health')" 2>/dev/null; then
    docker compose ps
    echo "배포 완료 (version $APP_VERSION)"
    exit 0
  fi
  sleep 3
done
docker compose logs --tail 50 api
echo "ERROR: 헬스 체크 실패"; exit 1
