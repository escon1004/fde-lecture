#!/usr/bin/env bash
# 4강 실습 05~07 · 가상환경(venv) 만들고 패키지 설치 (macOS / Linux)
# 실행:  bash setup.sh
set -e

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

if [ ! -f .env ]; then
  cp .env.example .env
  echo ".env 파일을 만들었습니다. (LLM 키는 필요 없음 · APP_PORT 만 필요 시 변경)"
fi
echo "설치 완료. 가상환경 활성화:  source .venv/bin/activate   테스트:  pytest -v"
