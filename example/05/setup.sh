#!/usr/bin/env bash
# 실습 05 · 가상환경(venv) 만들고 패키지 설치 (macOS / Linux)
# 실행:  bash setup.sh
set -e

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

if [ ! -f .env ]; then
  cp .env.example .env
  echo ".env 파일을 만들었습니다. TAVILY_API_KEY / OPENROUTER_KEY를 입력하세요."
fi
echo "설치 완료. 가상환경 활성화:  source .venv/bin/activate"
