# 실습 12 · 조사 Agent → 보고서 Agent (A2A)

주제를 조사 Agent에게 맡기고, 결과를 보고서 Agent에게 넘겨 `report.md`를 만드는 예제

| 파일 | 역할 |
|---|---|
| `research_server.py` | 조사 Agent · `data/`의 md 파일을 읽는 툴 2개 · 9001 포트 |
| `report_server.py` | 보고서 Agent · 툴 없음 · 9002 포트 |
| `run.py` | 주제 → 조사 → 형식 확인 → 보고서 → 저장 |
| `a2a_common.py` | LLM 연결 · Agent Card · A2A 서버 |
| `data/` | 조사할 자료 (본인 주제 자료로 교체) |

## 1. 설치 (처음 한 번)
- Windows: `.\setup.ps1` (막히면 `Set-ExecutionPolicy -Scope Process Bypass` 먼저)
- macOS · Linux: `bash setup.sh`
- `.env`에 `OPENROUTER_KEY` 입력

## 2. 실행 (터미널 3개, 모두 가상환경 켠 상태)
```
python research_server.py
python report_server.py
python run.py "조사할 주제"
```
