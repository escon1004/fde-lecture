# 실습 05 · MCP 서버를 로컬 HTTP로 띄우고 Agent로 연결하기

실습 04에서 코드 안에 `@tool`로 만든 툴을 **별도 MCP 서버(HTTP)** 로 옮기고,
**Tavily API로 웹 검색 툴**을 직접 만들어 추가한 뒤, LangChain Agent가 그 서버에 접속해 툴을 가져다 쓰는 예제입니다.

> Tavily도 공식 MCP 서버를 제공하지만, 이 실습은 **MCP를 직접 구축**하는 데 의의를 두고 Tavily **API**를 감싸서 우리 MCP 서버의 툴로 만듭니다.

```
[mcp_server.py]  ── HTTP (localhost:8000/mcp) ──>  [mcp_agent.py]
 툴 제공 (MCP 서버)                                  툴 목록 조회 → create_agent 등록 → 호출
 · get_weather · calculate
 · web_search · web_extract (Tavily API)
```

## 파일

| 파일 | 역할 |
|---|---|
| `mcp_server.py` | FastMCP로 툴 4개를 Streamable HTTP 서버로 제공 |
| `check_mcp.py` | LLM 없이 서버 연결 · 툴 호출만 확인 (OpenRouter 키 불필요) |
| `mcp_agent.py` | MCP 서버의 툴을 받아 `create_agent`로 Agent 실행 (OpenRouter) |
| `setup.ps1` / `setup.sh` | 가상환경(venv) 생성 + 패키지 설치 + `.env` 생성 |
| `.env.example` | 키 입력 양식 → `.env`로 복사해서 사용 |

## 1. 받기

```bash
git clone https://github.com/escon1004/fde-lecture.git
cd fde-lecture/example/05
```

## 2. 가상환경 + 패키지 설치 (처음 한 번)

**Windows (PowerShell)**

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass   # 스크립트 실행이 막혀 있을 때만
.\setup.ps1
```

**macOS / Linux**

```bash
bash setup.sh
```

스크립트가 하는 일 (직접 해도 됨)

```bash
python -m venv .venv
# Windows: .\.venv\Scripts\Activate.ps1   /   macOS·Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # Windows: Copy-Item .env.example .env
```

## 3. 키 입력 (`.env`)

```
TAVILY_API_KEY=tvly-...      # https://www.tavily.com → API Keys
OPENROUTER_KEY=sk-or-...     # https://openrouter.ai
```

`.env`는 `.gitignore`에 포함되어 **git에 올라가지 않습니다.**

## 4. 실행 (터미널 2개)

먼저 두 터미널 모두 가상환경 활성화

```powershell
# Windows
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

**터미널 1 · MCP 서버 실행** (켜둔 채로 유지)

```bash
python mcp_server.py
```

→ `Uvicorn running on http://127.0.0.1:8000` 이 보이면 성공

**터미널 2 · 연결 확인** (OpenRouter 키 없이 툴만 직접 호출)

```bash
python check_mcp.py
```

**터미널 2 · Agent 실행**

```bash
python mcp_agent.py
```

서버 종료: 터미널 1에서 `Ctrl + C`

## 실습 04와 달라진 점

- 툴 정의: `@tool` → `@mcp.tool()` (MCP 서버 쪽)
- 툴 등록: 함수를 직접 넣는 대신 `await client.get_tools()`로 **서버에서 받아온 툴**을 `create_agent(tools=...)`에 등록
- 호출: MCP 툴은 비동기 → `agent.ainvoke(...)`
- 키 관리: 코드에 쓰지 않고 `.env` + `load_dotenv()`
- 같은 서버를 Claude · GPT · Gemini 등 MCP를 지원하는 다른 Agent에서도 그대로 연결 가능
