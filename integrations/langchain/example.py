"""Run every task once with the sample request bodies.
    pip install -r requirements.txt && python example.py
Uses the free trial unless ALLAI_API_KEY is set (the trial allows 3 calls a day, so set a key to run all ten)."""
import json
import pathlib
import sys

import allai_tools as t

SAMPLES = pathlib.Path(__file__).resolve().parent.parent / "sample-requests"
ONLY = set(sys.argv[1:])

unknown = ONLY - set(t.TOOL_SLUGS)
if unknown:
    print(f"Unknown tool name(s): {', '.join(sorted(unknown))}", file=sys.stderr)
    sys.exit(2)

errors = 0
for tool in t.ALL_TOOLS:
    if ONLY and tool.name not in ONLY:
        continue
    sample_path = SAMPLES / f"{t.TOOL_SLUGS[tool.name]}.json"
    args = json.loads(sample_path.read_text(encoding="utf-8"))
    res = tool.invoke(args)
    if "error" in res:
        errors += 1
    result_keys = list((res.get("result") or {}).keys())[:6] if isinstance(res.get("result"), dict) else []
    print(
        tool.name,
        "->",
        json.dumps({k: v for k, v in res.items() if k != "result"}),
        "| result keys:",
        result_keys,
    )

if errors:
    sys.exit(1)
