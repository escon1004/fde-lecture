#!/bin/sh
# 4강 실습 06 · 서버 최초 준비 (Ubuntu · 한 번만 실행)
# 사용:  ssh ubuntu@서버IP  →  curl -fsSL <이 파일 raw 주소> | sh   또는 파일을 복사해서  sh server_setup.sh
# 하는 일: 1) Docker 설치  2) 현재 사용자를 docker 그룹에 추가  3) 배포 폴더 생성  4) (선택) 저장소 클론
set -eu
APP_DIR=/opt/taskapi
REPO_URL="${REPO_URL:-}"      # git pull 방식으로 배포할 때만: REPO_URL=https://github.com/<계정>/<저장소>.git

# 1) Docker + compose 플러그인 (공식 설치 스크립트)
if ! command -v docker >/dev/null 2>&1; then
  curl -fsSL https://get.docker.com | sudo sh
fi
docker --version
docker compose version

# 2) sudo 없이 docker 실행 (배포 스크립트가 sudo 없이 docker 를 씀) · 다시 로그인해야 적용
sudo usermod -aG docker "$USER"

# 3) 배포 폴더 · 소유자를 접속 사용자로
sudo mkdir -p "$APP_DIR"
sudo chown "$USER":"$USER" "$APP_DIR"
[ -f "$APP_DIR/.env" ] || echo "APP_PORT=8000" > "$APP_DIR/.env"

# 4) (선택) git pull 방식: 서버에 저장소를 받아 두고 서버에서 빌드
if [ -n "$REPO_URL" ] && [ ! -d "$APP_DIR/src/.git" ]; then
  sudo apt-get install -y git
  git clone "$REPO_URL" "$APP_DIR/src"
fi

echo "준비 완료 · 로그아웃 후 다시 접속하면 docker 를 sudo 없이 쓸 수 있음"
echo "방화벽(보안 그룹)에서 22(SSH) · 8000(API) 포트를 열어 두세요"
