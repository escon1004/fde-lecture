"""Langfuse SDK v2 + LangChain 1.x 호환 shim.

Langfuse 서버가 v2(2.95.x)라서 SDK도 v2(`langfuse<3`)를 써야 하는데,
v2 SDK의 `langfuse.callback`은 LangChain 1.x에서 사라진 모듈
(`langchain.callbacks.base`, `langchain.schema.*`)을 import 한다.
같은 내용이 `langchain_core`에 있으므로, langfuse를 import 하기 **전에** 이 파일을 import 한다.

    import lf_shim  # 반드시 langfuse import 보다 먼저
    from langfuse.callback import CallbackHandler
"""
import sys, types
import langchain_core.agents as agents
import langchain_core.callbacks.base as cb
import langchain_core.documents as docs

for n in ("langchain.callbacks", "langchain.schema"):
    sys.modules.setdefault(n, types.ModuleType(n))
sys.modules["langchain.callbacks.base"] = cb
sys.modules["langchain.schema.agent"] = agents
sys.modules["langchain.schema.document"] = docs
