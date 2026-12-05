# 실습 07 · Agent 2 Agent (A2A)

LangChain `create_agent`로 만든 Agent 2개를 각각 **A2A 서버**로 띄우고, A2A 프로토콜로 서로 대화시키는 예제

| 파일 | 역할 |
|---|---|
| `a2a_common.py` | LLM 설정 · `create_agent` · A2A 서버 연결(AgentExecutor · Agent Card · JSON-RPC) |
| `agent1_server.py` | Agent 1 · 기획자 (http://localhost:9001) |
| `agent2_server.py` | Agent 2 · 개발자 (http://localhost:9002) |
| `talk.py` | A2A 클라이언트 · Agent Card 읽기 → 두 Agent 메시지 번갈아 전달 |

## 1. 받기 + 가상환경 설치 (처음 한 번)

```bash
git clone https://github.com/escon1004/fde-lecture.git
cd fde-lecture/example/07
```

```powershell
# Windows (PowerShell)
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

## 3. 가상환경 활성화 (터미널마다)

```powershell
.\.venv\Scripts\Activate.ps1      # Windows
```

```bash
source .venv/bin/activate         # macOS / Linux
```

## 4. 실행 (터미널 3개)

```bash
# 터미널 1 · Agent 1 (기획자)
python agent1_server.py

# 터미널 2 · Agent 2 (개발자)
python agent2_server.py

# 터미널 3 · 대화 시작
python talk.py
```

Agent Card 확인: 브라우저에서 http://localhost:9001/.well-known/agent-card.json

## 흐름

1. `talk.py`가 두 Agent의 **Agent Card**(`/.well-known/agent-card.json`)를 읽음
2. 주제를 Agent 1에게 `message/send`(JSON-RPC)로 전달
3. Agent 1의 답 → Agent 2에게, Agent 2의 답 → Agent 1에게 … 번갈아 전달 (`TURNS` 만큼)
4. 같은 `context_id`로 보내면 같은 대화로 이어짐 (각 Agent가 대화 기록 유지)
