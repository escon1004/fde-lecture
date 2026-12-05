# 실습 05 · 가상환경(venv) 만들고 패키지 설치 (Windows PowerShell)
# 실행:  .\setup.ps1
# 스크립트 실행이 막혀 있으면 먼저:  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt

if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host ".env 파일을 만들었습니다. TAVILY_API_KEY / OPENROUTER_KEY를 입력하세요."
}
Write-Host "설치 완료. 가상환경 활성화:  .\.venv\Scripts\Activate.ps1"
