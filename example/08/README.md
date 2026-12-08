# 4강 실습 01~04 · Multi Agent Orchestration 패턴

여러 Agent를 **어떻게 엮을지** 5가지 패턴을 짧은 코드로 비교하는 예제
시나리오는 3강 실습 06 **개발 프로젝트 관리 시스템**(칸반 · 간트 · Task · 문서)에 기능을 추가하는 상황

- 이 실습의 Agent = 역할(system prompt)이 정해진 LLM 호출 1번 (`common.py` 의 `ask()`)
- 툴 없이 단순하게 → 패턴의 **흐름**만 보이게
- 모델: OpenRouter `openai/gpt-5.4-nano` (3강 실습 04 · 05 · 07과 동일)

## 파일

| 파일 | 4강 실습 | 패턴 | 흐름 |
|---|---|---|---|
| `common.py` | 01~04 | 공통 | 모델 생성 · `ask` / `aask`(비동기) / `ask_json` · 출력 도우미 |
| `01_chaining.py` | 01 | 순차 연결 | 요구사항 1줄 → 기획 Agent(기능 목록) → PM Agent(Task 목록) |
| `02_routing.py` | 01 | 분기 | 분류 Agent → 기획 / 개발 / 일정 Agent 중 하나만 실행 |
| `03_parallel.py` | 02 | 병렬 | 프론트 · 백엔드 · QA Agent 동시 검토 → 정리 Agent가 합침 · 순차 대비 시간 비교 |
| `04_orchestrator.py` | 03 | 지휘 · 작업 | 지휘 Agent가 작업 분해(JSON) → 작업 Agent 병렬 실행 → 지휘 Agent가 통합 |
| `05_evaluator.py` | 04 | 작성 · 평가 반복 | 작성 Agent → 평가 Agent(점수 · 피드백) → 8점 이상까지 최대 3회 수정 |
| `outputs/` | | | 실제 실행 결과 (각 파일 1회 실행분) |

## 1. 받기 + 가상환경 설치 (처음 한 번)

```bash
git clone https://github.com/escon1004/fde-lecture.git
cd fde-lecture/example/08
```

```powershell
# Windows (PowerShell)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass   # 스크립트 실행이 막혀 있을 때만
.\setup.ps1
```

```bash
# macOS / Linux
bash setup.sh
```

## 2. `.env`에 키 입력

```
OPENROUTER_KEY=sk-or-...     # https://openrouter.ai
```

`.env`는 `.gitignore`에 포함되어 **git에 올라가지 않습니다.**

## 3. 가상환경 활성화

```powershell
.\.venv\Scripts\Activate.ps1      # Windows
```

```bash
source .venv/bin/activate         # macOS / Linux
```

## 4. 실행 (순서대로 하나씩)

```bash
python 01_chaining.py
python 02_routing.py
python 03_parallel.py
python 04_orchestrator.py
python 05_evaluator.py
```

- 서버 없이 터미널 1개로 실행
- Windows에서 이모지가 깨지면: `$env:PYTHONIOENCODING="utf-8"`

## 패턴별 보는 곳

| 패턴 | 코드에서 볼 곳 | 언제 쓰나 |
|---|---|---|
| 순차 연결 | 1단계 출력 → 2단계 입력 · 중간 `assert` 검사 | 단계가 정해진 일 |
| 분기 | `route()` 결과로 `AGENTS[kind]` 선택 · 없으면 `DEFAULT` | 요청 종류마다 전문가가 다를 때 |
| 병렬 | `asyncio.gather(...)` · 순차 / 병렬 소요 시간 출력 | 서로 기다릴 필요 없는 검토 · 조사 |
| 지휘 · 작업 | `plan()` 이 JSON으로 작업 목록 생성 → `run_workers()` → `synthesize()` | 작업 개수 · 종류를 미리 정할 수 없을 때 |
| 작성 · 평가 반복 | `CRITERIA` 기준표 · `PASS_SCORE` · `MAX_ROUNDS` | 품질 기준이 글로 명확할 때 |

## 호출 횟수 (1회 실행 기준)

| 파일 | LLM 호출 |
|---|---|
| 01 | 2 |
| 02 | 6 (분류 3 + 답변 3) |
| 03 | 7 (순차 비교 3 + 병렬 3 + 정리 1) |
| 04 | 2 + 작업 Agent 수 (보통 6) |
| 05 | 2 × 반복 횟수 (최대 6) |
