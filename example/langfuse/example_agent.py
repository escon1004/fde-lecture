"""Langfuse(v2 서버) + LangChain 1.x `create_agent` 예제.

- 모델: Cloudflare AI Gateway(my-tencent / custom-tencent) 경유 `deepseek-v4.1-flash-1214`
- 이 파일 하나로 실행된다. 맨 위 "호환 shim"은 Langfuse v2 SDK가 LangChain 1.x에서
  사라진 옛 모듈 이름을 import 해서 깨지는 문제를 잇는 코드다. (서버를 v3로 올리고 SDK도 v3로 쓰면 필요 없음)

설치
    pip install "langfuse<3" langchain langchain-deepseek

환경변수 (키는 코드에 쓰지 말 것)
    CLOUDFLARE_ACCOUNT_ID   계정 ID (별도 제공)
    LLM_API_KEY             API 키 (별도 제공)
    LLM_BASE_URL            (선택) 제한 프록시(Worker) 주소. 있으면 계정 ID 없이 이 주소로 호출
    LANGFUSE_HOST           https://langfuse.bluestar.games
    LANGFUSE_PUBLIC_KEY     pk-lf-...
    LANGFUSE_SECRET_KEY     sk-lf-...
    TEAM_ID                 (선택) 팀·참가자 이름. Langfuse의 user_id로 기록됨

실행
    python example_agent.py
"""
import os
import sys
import types

# ── 호환 shim: 반드시 `langfuse` import 보다 먼저 ─────────────────────────────
# Langfuse v2 SDK는 `langchain.callbacks.base`, `langchain.schema.*`를 import 하는데
# LangChain 1.x에는 없다. 같은 클래스가 langchain_core에 있으니 옛 이름을 새 위치에 연결한다.
import langchain_core.agents as _agents
import langchain_core.callbacks.base as _cb
import langchain_core.documents as _docs

for _n in ("langchain.callbacks", "langchain.schema"):
    sys.modules.setdefault(_n, types.ModuleType(_n))
sys.modules["langchain.callbacks.base"] = _cb
sys.modules["langchain.schema.agent"] = _agents
sys.modules["langchain.schema.document"] = _docs
# ──────────────────────────────────────────────────────────────────────────────

from langchain.agents import create_agent
from langchain_core.runnables import RunnableLambda
from langchain_core.tools import tool
from langchain_deepseek import ChatDeepSeek
from langfuse.callback import CallbackHandler

BASE_URL = os.environ.get("LLM_BASE_URL") or (
    "https://gateway.ai.cloudflare.com/v1/"
    f"{os.environ['CLOUDFLARE_ACCOUNT_ID']}/my-tencent/custom-tencent"
)


@tool
def add(a: int, b: int) -> int:
    """두 정수를 더한다."""
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """두 정수를 곱한다."""
    return a * b


llm = ChatDeepSeek(
    model="deepseek-v4.1-flash-1214",
    api_key=os.environ["LLM_API_KEY"],
    api_base=BASE_URL,
    max_tokens=1500,  # 생각(reasoning)에도 토큰을 쓰므로 넉넉히
)
agent = create_agent(llm, [add, multiply])


def to_chat(m) -> dict:
    """LangChain 메시지 → {role, content} 형식. Langfuse는 이 형식을 턴(user/assistant/tool)별로 나눠 보여 준다."""
    role = {"human": "user", "ai": "assistant"}.get(m.type, m.type)
    d = {"role": role, "content": m.content}
    if m.type == "ai":
        calls = [
            {"id": c["id"], "type": "function", "function": {"name": c["name"], "arguments": c["args"]}}
            for c in m.tool_calls
        ]
        if calls:
            d["tool_calls"] = calls
        if m.additional_kwargs.get("reasoning_content"):
            d["reasoning_content"] = m.additional_kwargs["reasoning_content"]  # 모델의 생각 과정
    if m.type == "tool":
        d["name"], d["tool_call_id"] = m.name, m.tool_call_id
    return d


# 트레이스 맨 위 Input/Output이 agent 상태(messages JSON 통째)가 아니라 턴별 대화로 보이게 감싼다.
chain = (
    RunnableLambda(lambda msgs: {"messages": msgs}).with_config(run_name="input")
    | agent
    | RunnableLambda(lambda r: [to_chat(m) for m in r["messages"]]).with_config(run_name="conversation")
)


def run(question: str, user_id: str, session_id: str) -> str:
    handler = CallbackHandler(
        user_id=user_id,        # 누가 호출했나 (팀·참가자)
        session_id=session_id,  # 어느 실행인가
        trace_name="example-agent",
        tags=["league"],
    )
    conversation = chain.invoke(
        [{"role": "user", "content": question}],
        config={"callbacks": [handler]},
    )
    handler.flush()  # 종료 전에 전송 보장
    return conversation[-1]["content"]  # 마지막 assistant 답


if __name__ == "__main__":
    print(run("(12 + 30) 곱하기 7은?", os.environ.get("TEAM_ID", "team-a"), "example-001"))
