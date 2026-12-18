"""Langfuse SDK v2 + LangChain 1.x 호환 shim.

Langfuse 서버가 v2(2.95.x)라서 SDK도 v2(`langfuse<3`)를 써야 하는데,
v2 SDK의 `langfuse.callback`은 LangChain 1.x에서 사라진 모듈
(`langchain.callbacks.base`, `langchain.schema.*`)을 import 한다.
같은 내용이 `langchain_core`에 있으므로, langfuse를 import 하기 **전에** 이 파일을 import 한다.

    import lf_shim  # 반드시 langfuse import 보다 먼저
    from langfuse.callback import CallbackHandler
"""
import sys
import types

import langchain_core.agents as _agents
import langchain_core.callbacks.base as _callbacks_base
import langchain_core.documents as _documents

for _name in ("langchain.callbacks", "langchain.schema"):
    sys.modules.setdefault(_name, types.ModuleType(_name))
sys.modules["langchain.callbacks.base"] = _callbacks_base
sys.modules["langchain.schema.agent"] = _agents
sys.modules["langchain.schema.document"] = _documents
