import argparse
import asyncio
import json
from pathlib import Path
from agents.coordinator import run

ROOT = Path(__file__).resolve().parent

async def demo(local=False):
    case = json.loads((ROOT / "case.json").read_text())
    state = await run(case, ROOT / "run.jsonl", use_kernel=not local)
    print("Execution mode:", state["mode"])
    for event in state["trace"]:
        print(f'{event["agent"]:12} {event["result"]}')
    for cid in state["ranked"]:
        p = state["profiles"][cid]
        slot = state["appointments"].get(cid, "no appointment")
        print(f'{cid} | {p["score"]} | {p["reason"]} | {slot}')
    return state

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--local", action="store_true")
    asyncio.run(demo(parser.parse_args().local))
