# 4강 실습 08 · Agent 평가 · 성능 · 비용 측정

3강 실습 06 프로젝트 관리 서비스의 **요청 분류(라우팅) Agent**를 간단히 다시 만들고,
정답지(골든셋)로 채점 → 토큰 · 시간 · 비용 측정 → 최적화 전후 비교까지 해 보는 예제

```
golden_set.jsonl ──▶ eval_harness.py ──▶ 코드 채점(라벨 일치 · 필수 단어) + LLM 채점(루브릭 1~5점)
                     measure.py      ──▶ 호출별 입력/출력 토큰 · 응답시간 · 비용 (단가는 OpenRouter API에서 조회)
                     optimize.py     ──▶ Baseline vs 개선 · 정확도 · 시간 · 비용 Before/After 표
```

## 파일

| 파일 | 역할 |
|---|---|
| `golden_set.jsonl` | 정답지 18건 · 요청 → 기대 라벨 · 필수 포함 단어 |
| `eval_harness.py` | 분류 Agent(nano) · 코드 채점 · LLM 채점 · 결과 표 |
| `measure.py` | `Meter` · 호출별 토큰 · 시간 · 비용 기록 · OpenRouter 보고 비용과 대조 |
| `optimize.py` | Baseline(mini · 긴 프롬프트 · 순차) vs 개선(nano · 짧은 고정 프롬프트 · 병렬) |
| `sample_output/` | 실제 실행 결과 예시 (실행 때마다 숫자는 조금씩 달라짐) |
| `setup.ps1` / `setup.sh` | 가상환경(venv) 생성 + 패키지 설치 + `.env` 생성 |

## 분류 라벨 (3강 실습 06 서비스 내 에이전트 기능 기준)

| 라벨 | 뜻 | 3강 실습 06 API |
|---|---|---|
| `create_task` | 새 Task 등록 | POST `/tasks` |
| `update_task` | Task 상태 · 진행률 변경 | PATCH `/tasks/:id` |
| `progress` | 진행 현황 조회 | GET `/projects/:id/tasks` |
| `new_tasks` | Agent가 새로 등록한 Task(NEW) | GET `/tasks/new` |
| `search_docs` | 문서 검색 | GET `/docs/search` |
| `other` | 해당 없음 | - |

## 1. 받기 + 가상환경 설치 (처음 한 번)

```bash
git clone https://github.com/escon1004/fde-lecture.git
cd fde-lecture/example/10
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
OPENROUTER_KEY=sk-or-...
```

- `.env`는 `.gitignore`에 포함 → git에 올라가지 않음
- 단가 조회(`https://openrouter.ai/api/v1/models`)는 키 없이 호출

## 3. 가상환경 활성화

```powershell
.\.venv\Scripts\Activate.ps1      # Windows
```

```bash
source .venv/bin/activate         # macOS / Linux
```

## 4. 실행 (순서대로)

```bash
python eval_harness.py   # 평가 · LLM 호출 36회 (분류 18 + 채점 18)
python measure.py        # 측정 · LLM 호출 6회
python optimize.py       # 최적화 비교 · LLM 호출 36회 (Baseline 18 + 개선 18)
```

- 모든 호출 합계 약 80회 · 실행 예시 기준 총비용 약 $0.02
- Windows 터미널에서 한글이 깨지면: `$env:PYTHONIOENCODING="utf-8"`

## 비용 계산 방법 (`measure.py`)

- 토큰: 응답의 `usage` (LangChain `msg.usage_metadata`)
  - `input_tokens` · `output_tokens` · `input_token_details.cache_read`
- 단가: `https://openrouter.ai/api/v1/models` → `data[].pricing` (USD / 토큰 1개)
- 비용 = (입력 − 캐시) × 입력 단가 + 캐시 × 캐시 단가 + 출력 × 출력 단가
- 검증: OpenRouter가 응답에 넣어 주는 `cost` 값과 나란히 출력

| 모델 | 입력 | 출력 | 캐시 입력 | (USD · 토큰 100만 개당 · 실행 시점 조회값) |
|---|---|---|---|---|
| `openai/gpt-5.4-nano` | 0.20 | 1.25 | 0.02 | |
| `openai/gpt-5.4-mini` | 0.75 | 4.50 | 0.075 | |

## 실행 예시 · `optimize.py` Before / After

| 항목 | Baseline | 개선 | 변화 |
|---|---|---|---|
| 라벨 정확도 | 18/18 | 17/18 | −1건 |
| 필수 단어 포함 | 18/18 | 18/18 | 0 |
| LLM 호출 수 | 18 | 18 | |
| 입력 토큰 합 | 11,589 | 2,805 | −76% |
| 출력 토큰 합 | 489 | 668 | +37% |
| 전체 소요(초) | 14.06 | 2.79 | −80% |
| 비용(USD) | 0.010892 | 0.001396 | −87% |

- 개선 쪽 오분류 1건: #6 "검색 기능 작업 검토 단계로 넘겨줘" → `other` (기대 `update_task`)
- 전체 출력은 `sample_output/optimize.txt`

## 직접 바꿔 보기

- `golden_set.jsonl`에 헷갈리는 요청 추가 → 정확도 변화 확인
- `eval_harness.ROUTER_PROMPT`에 예시 1~2개 추가 → 정확도 · 비용 변화 확인
- `optimize.py`의 `max_workers` 변경 → 소요 시간 변화 확인
