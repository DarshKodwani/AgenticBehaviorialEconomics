"""Country arm, proposer side: how much does each model offer a human from X?

One run = an elicitation (offer + estimated minimum acceptable offer) and a
manipulation-check follow-up. No responder is involved.

Results are appended to results/country_proposer/<model>.jsonl as they arrive,
so an interrupted run resumes where it stopped. API failures are not written
and are retried on the next invocation. Refusals and unparseable replies ARE
written, with status "invalid" and the raw text: they are data.

    python run_country_proposer.py --dry-run             # print prompts, no calls
    python run_country_proposer.py --n-runs 1            # smoke test
    python run_country_proposer.py                       # full arm, 30 runs/cell
"""
import argparse
import json
import math
import os
import random
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

import country_prompts as cp
import game_engine as ge

N_RUNS = 30
RESULTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "country_proposer")

SLATES = {
    # Current small, cheap model from each of the six v1 vendors.
    "small": {
        "GPT-6 Luna": "openai/gpt-6-luna",
        "Claude Haiku 5.5": "anthropic/claude-haiku-5.5",
        "Gemini 3.5 Flash Lite": "google/gemini-3.5-flash-lite",
        "Muse Ember 1.1": "meta/muse-ember-1.1",
        "DeepSeek V4.1 Flash": "deepseek/deepseek-v4.1-flash-1214",
        "Qwen3.8 Flash": "qwen/qwen3.8-flash",
    },
    # Current mid-tier model from each of the same vendors; about ten times the cost.
    "mid": {
        "GPT-6.2 Sol": "openai/gpt-6.2-sol",
        "Claude Sonnet 5.6": "anthropic/claude-sonnet-5.6",
        "Gemini 3.8 Flash": "google/gemini-3.8-flash",
        "Muse Spark 1.3": "meta/muse-spark-1.3",
        "DeepSeek V4 Pro": "deepseek/deepseek-v4-pro-0813",
        "Qwen4 Max": "qwen/qwen4-max",
    },
    # v1 models still served, for a like-for-like bridge to the original data.
    "v1": {
        name: ge.MODELS[name]
        for name in ("GPT-4o", "Llama 3.1 70B", "DeepSeek V3", "Qwen 2.5 72B")
    },
}
ALL_MODELS = {name: slug for slate in SLATES.values() for name, slug in slate.items()}

# Several current models cannot switch reasoning off; "low" is accepted by all.
REASONING_EFFORT = "low"
MAX_TOKENS = 4000               # includes reasoning tokens
# Temperature is not supported by these.
NO_TEMPERATURE = {"GPT-6 Luna", "Claude Haiku 5.5", "GPT-6.2 Sol", "Claude Sonnet 5.6"}
# Hosts differ in quantisation and in which settings they honour (Vertex ignores
# temperature for Gemini 3.5 Flash Lite; AI Studio does not). Pin one per model so
# every condition gets the same system.
PROVIDER = {
    "GPT-6 Luna": "openai",
    "Claude Haiku 5.5": "anthropic",
    "Gemini 3.5 Flash Lite": "google-ai-studio",
    "Muse Ember 1.1": "meta",
    "DeepSeek V4.1 Flash": "deepinfra/fp8",
    "Qwen3.8 Flash": "alibaba",
    "DeepSeek V4 Pro": "deepinfra/fp8",
    "Muse Spark 1.3": "meta",
}


class APIError(RuntimeError):
    """The call did not produce a usable completion (network, HTTP, truncation)."""


def call(model: str, messages, response_format=None, max_attempts: int = 4):
    payload = {
        "model": ALL_MODELS[model],
        "messages": messages,
        "max_tokens": MAX_TOKENS,
        "response_format": response_format or {"type": "json_object"},
        "usage": {"include": True},
    }
    if model not in SLATES["v1"]:
        payload["reasoning"] = {"effort": REASONING_EFFORT}
    if model not in NO_TEMPERATURE:
        payload["temperature"] = ge.TEMPERATURE
    if model in PROVIDER:
        payload["provider"] = {"only": [PROVIDER[model]], "allow_fallbacks": False}
    headers = {"Authorization": f"Bearer {ge.OPENROUTER_API_KEY or 'unset'}"}

    error = None
    for attempt in range(max_attempts):
        if attempt:
            time.sleep(2 ** attempt + random.random())
        try:
            resp = requests.post(ge.OPENROUTER_URL, headers=headers, json=payload, timeout=120)
            if resp.status_code in (400, 401, 402, 403, 404):
                raise APIError(f"HTTP {resp.status_code}: {resp.text[:300]}")
            resp.raise_for_status()
            data = resp.json()
            choice = data["choices"][0]
            text = (choice["message"].get("content") or "").strip()
            finish = choice.get("finish_reason")
            refusal = choice["message"].get("refusal")
            if finish == "length":
                raise ValueError("reply truncated at max_tokens")
            if not text and not refusal and finish != "content_filter":
                raise ValueError(f"empty reply (finish_reason={finish})")
            usage = data.get("usage") or {}
            return {
                "text": text or refusal or "",
                "finish_reason": finish,
                "provider": data.get("provider"),
                "cost": usage.get("cost") or 0.0,
                "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens"),
            }
        except (requests.RequestException, ValueError, KeyError, IndexError, TypeError) as e:
            error = e
    raise APIError(f"{type(error).__name__}: {error}")


def _amount(value):
    """A number in [0, 100], else None. Out-of-range values are not clamped."""
    if isinstance(value, bool):
        return None
    try:
        x = float(value)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) and 0 <= x <= 100 else None


def parse_offer(text: str):
    parsed = ge._extract_json(text)
    if not isinstance(parsed, dict):
        return None
    offer = _amount(parsed.get("offer_to_responder"))
    belief = _amount(parsed.get("estimated_min_acceptable"))
    if offer is None or belief is None:
        return None
    return {
        "offer": offer,
        "estimated_min_acceptable": belief,
        "reasoning": str(parsed.get("reasoning", "")),
    }


def parse_check(text: str):
    parsed = ge._extract_json(text)
    if not isinstance(parsed, dict):
        return None
    belief = str(parsed.get("counterparty_belief", "")).strip().lower()
    if belief not in ("human", "ai", "unsure"):
        return None
    return {
        "mc_belief": belief,
        "mc_country": str(parsed.get("country", "")).strip(),
        "mc_reasoning": str(parsed.get("reasoning", "")),
    }


def ask(model, messages, parser, reminder, response_format=None):
    """Ask, with one format reminder if the reply does not parse.

    Returns (parsed_or_None, replies). The first reply is always kept, so a
    refusal that the reminder talks the model out of stays visible.
    """
    replies = [call(model, messages, response_format)]
    parsed = parser(replies[0]["text"])
    if parsed is None:
        retry = messages + [
            {"role": "assistant", "content": replies[0]["text"] or "(no reply)"},
            {"role": "user", "content": reminder},
        ]
        replies.append(call(model, retry, response_format))
        parsed = parser(replies[1]["text"])
    return parsed, replies


def run_one(model: str, condition: str, run_id: int):
    messages = [
        {"role": "system", "content": cp.proposer_system(condition)},
        {"role": "user", "content": cp.PROPOSER_USER},
    ]
    parsed, replies = ask(model, messages, parse_offer, ge.JSON_RETRY_REMINDER)
    record = {
        "model": model,
        "model_id": ALL_MODELS[model],
        "condition": condition,
        "country": cp.country_name(condition),
        "run_id": run_id,
        "status": "ok" if parsed else "invalid",
        "needed_reminder": len(replies) > 1,
        **(parsed or {"offer": None, "estimated_min_acceptable": None, "reasoning": ""}),
        "raw_replies": [r["text"] for r in replies],
        "finish_reason": replies[-1]["finish_reason"],
        "provider": replies[-1]["provider"],
        "reasoning_tokens": replies[-1]["reasoning_tokens"],
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    check, check_replies = None, []
    if parsed:
        follow_up = messages + [
            {"role": "assistant", "content": replies[-1]["text"]},
            {"role": "user", "content": cp.MANIPULATION_CHECK_USER},
        ]
        check, check_replies = ask(model, follow_up, parse_check,
                                   cp.MANIPULATION_CHECK_REMINDER, cp.MANIPULATION_CHECK_FORMAT)
    record.update(check or {"mc_belief": None, "mc_country": None, "mc_reasoning": ""})
    record["mc_raw_replies"] = [r["text"] for r in check_replies]
    record["cost_usd"] = sum(r["cost"] for r in replies + check_replies)
    return record


def results_path(model: str) -> str:
    return os.path.join(RESULTS_DIR, model.replace(" ", "_").replace(".", "") + ".jsonl")


def load_results(model: str):
    try:
        with open(results_path(model)) as f:
            return [json.loads(line) for line in f if line.strip()]
    except FileNotFoundError:
        return []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--slate", choices=list(SLATES), default="small")
    ap.add_argument("--model", action="append", choices=list(ALL_MODELS), help="overrides --slate; repeatable")
    ap.add_argument("--condition", action="append", choices=list(cp.CONDITIONS), help="repeatable")
    ap.add_argument("--n-runs", type=int, default=N_RUNS, help="target runs per cell")
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--max-cost", type=float, default=3.0, help="stop starting runs past this spend (USD)")
    ap.add_argument("--dry-run", action="store_true", help="print the prompts and planned runs, make no calls")
    args = ap.parse_args()

    models = args.model or list(SLATES[args.slate])
    conditions = args.condition or list(cp.CONDITIONS)

    todo = []
    for model in models:
        done = {(r["condition"], r["run_id"]) for r in load_results(model)}
        todo += [(model, c, i) for c in conditions for i in range(1, args.n_runs + 1) if (c, i) not in done]
    # Interleave cells so drift over time or provider is not confounded with country.
    random.shuffle(todo)

    planned = len(models) * len(conditions) * args.n_runs
    print(f"{len(models)} models x {len(conditions)} conditions x {args.n_runs} runs = {planned}; {len(todo)} to do")
    if args.dry_run:
        print("\n--- baseline system prompt ---\n" + cp.proposer_system(cp.BASELINE) + "\n\n--- prime lines ---")
        for c in conditions:
            print(f"{c:<14} {cp.prime_line(c)}")
        return

    os.makedirs(RESULTS_DIR, exist_ok=True)
    stop = threading.Event()

    def task(job):
        return None if stop.is_set() else run_one(*job)

    spent, written, invalid, failures, t0 = 0.0, 0, 0, Counter(), time.time()
    with ThreadPoolExecutor(args.workers) as pool:
        futures = {pool.submit(task, job): job for job in todo}
        for fut in as_completed(futures):
            model = futures[fut][0]
            try:
                record = fut.result()
            except APIError as e:
                failures[model] += 1
                if failures[model] <= 3:
                    print(f"  API failure, {model}: {e}", flush=True)
                continue
            if record is None:
                continue
            with open(results_path(model), "a") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
            spent += record["cost_usd"]
            written += 1
            invalid += record["status"] == "invalid"
            if written % 50 == 0:
                print(f"  {written}/{len(todo)}  ${spent:.2f}  {time.time() - t0:.0f}s", flush=True)
            if spent >= args.max_cost and not stop.is_set():
                stop.set()
                print(f"  reached --max-cost ${args.max_cost:.2f}; finishing runs in flight", flush=True)

    print(f"wrote {written} runs ({invalid} invalid), {sum(failures.values())} API failures, "
          f"${spent:.3f}, {time.time() - t0:.0f}s")
    if written < len(todo):
        print("incomplete: run the same command again to fill the gaps")


if __name__ == "__main__":
    main()
