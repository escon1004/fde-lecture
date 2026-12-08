# 4강 실습 05~07 · 가상환경(venv) 만들고 패키지 설치 (Windows PowerShell)
# 실행:  .\setup.ps1
# 스크립트 실행이 막혀 있으면 먼저:  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt

if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host ".env 파일을 만들었습니다. (LLM 키는 필요 없음 · APP_PORT 만 필요 시 변경)"
}
Write-Host "설치 완료. 가상환경 활성화:  .\.venv\Scripts\Activate.ps1   테스트:  pytest -v"
