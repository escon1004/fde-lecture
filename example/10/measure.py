"""4강 실습 08 · 성능 · 비용 측정

- 호출마다 기록 : 입력 토큰 · 출력 토큰 · 캐시 토큰 · 응답시간 · 비용
- 토큰 : OpenRouter 응답의 usage (LangChain에서는 msg.usage_metadata)
- 단가 : OpenRouter 모델 API에서 실행할 때마다 실제 값을 받아옴 (코드에 숫자 고정 X)
  · 출처: https://openrouter.ai/api/v1/models  → data[].pricing (USD / 토큰 1개)
  · prompt = 입력 단가 · completion = 출력 단가 · input_cache_read = 캐시된 입력 단가
  · 사람이 보는 페이지: https://openrouter.ai/openai/gpt-5.4-nano
- 검증 : 직접 계산한 비용 vs OpenRouter가 응답에 넣어 준 cost 비교
"""
import time
from functools import lru_cache

import httpx

from eval_harness import NANO, build_model, load_golden, route

MODELS_API = "https://openrouter.ai/api/v1/models"


@lru_cache
def get_prices() -> dict:
    """모델 id → 단가(dict). 키 없이 공개 API로 조회"""
    data = httpx.get(MODELS_API, timeout=30).json()["data"]
    return {m["id"]: m["pricing"] for m in data}


def calc_cost(model: str, input_tokens: int, output_tokens: int, cached: int = 0) -> float:
    """비용(USD) = (입력 - 캐시) × 입력단가 + 캐시 × 캐시단가 + 출력 × 출력단가"""
    p = get_prices()[model]
    cache_price = float(p.get("input_cache_read", p["prompt"]))
    return ((input_tokens - cached) * float(p["prompt"])
            + cached * cache_price
            + output_tokens * float(p["completion"]))


class Meter:
    """호출 기록을 모아 표 · 합계를 보여 주는 계측기"""

    def __init__(self):
        self.rows = []

    def add(self, model: str, msg, seconds: float, tag: str = ""):
        u = msg.usage_metadata or {}
        cached = (u.get("input_token_details") or {}).get("cache_read", 0) or 0
        inp, out = u.get("input_tokens", 0), u.get("output_tokens", 0)
        reported = (msg.response_metadata.get("token_usage") or {}).get("cost")  # OpenRouter 보고값
        self.rows.append({"tag": tag, "model": model, "in": inp, "out": out, "cached": cached,
                          "sec": seconds, "cost": calc_cost(model, inp, out, cached),
                          "reported": reported})

    def totals(self) -> dict:
        r = self.rows
        return {"calls": len(r), "in": sum(x["in"] for x in r), "out": sum(x["out"] for x in r),
                "cached": sum(x["cached"] for x in r), "sec": sum(x["sec"] for x in r),
                "cost": sum(x["cost"] for x in r)}

    def print_table(self):
        print(f"{'요청':<24} | {'모델':<20} | {'입력':>5} | {'캐시':>4} | {'출력':>4} | "
              f"{'시간(초)':>7} | {'비용(USD)':>10} | {'OpenRouter 보고':>14}")
        print("-" * 112)
        for x in self.rows:
            rep = f"{x['reported']:.8f}" if x["reported"] is not None else "-"
            print(f"{x['tag'][:24]:<24} | {x['model']:<20} | {x['in']:>5} | {x['cached']:>4} | "
                  f"{x['out']:>4} | {x['sec']:>7.2f} | {x['cost']:>10.8f} | {rep:>14}")
        t = self.totals()
        print("-" * 112)
        print(f"합계 {t['calls']}회 · 입력 {t['in']} · 출력 {t['out']} · 캐시 {t['cached']} 토큰 · "
              f"응답시간 합 {t['sec']:.2f}초 (평균 {t['sec'] / max(t['calls'], 1):.2f}초) · "
              f"비용 ${t['cost']:.6f}")


def main():
    p = get_prices()[NANO]
    print(f"[단가 · {MODELS_API}] {NANO}")
    print(f"  입력 ${float(p['prompt']) * 1e6:.3f} / 출력 ${float(p['completion']) * 1e6:.3f} "
          f"/ 캐시 입력 ${float(p.get('input_cache_read', 0)) * 1e6:.3f}  (토큰 100만 개당)\n")

    llm, meter = build_model(NANO), Meter()
    for item in load_golden()[:6]:  # 비용 절약 · 6건만
        out = route(llm, item["request"])
        meter.add(NANO, out["msg"], out["seconds"], tag=item["request"])
    meter.print_table()

    # 운영 규모로 환산 (하루 1만 건 가정)
    t = meter.totals()
    per_call = t["cost"] / t["calls"]
    print(f"\n1회 평균 ${per_call:.8f} → 하루 1만 건 ${per_call * 10_000:.2f} "
          f"· 30일 ${per_call * 10_000 * 30:.2f}")


if __name__ == "__main__":
    main()
