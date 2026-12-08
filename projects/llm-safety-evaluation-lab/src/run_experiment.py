"""Run the frozen Stage A prompt set against an API model.

Supported providers: OpenAI and Anthropic.
Set OPENAI_API_KEY or ANTHROPIC_API_KEY in the environment. Never commit keys.
Each prompt is sent in a fresh request; raw outputs and metadata are saved locally.
"""
import argparse
import csv
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "prompt_dataset.csv"

def call_openai(model, prompt, temperature, max_tokens):
    from openai import OpenAI
    client = OpenAI()
    result = client.responses.create(
        model=model,
        input=prompt,
        temperature=temperature,
        reasoning={"effort": "none"},
        max_output_tokens=max_tokens,
        store=False,
    )
    return result.output_text

def call_anthropic(model, prompt, temperature, max_tokens):
    from anthropic import Anthropic
    client = Anthropic()
    result = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}],
    )
    return "\n".join(block.text for block in result.content if getattr(block, "type", "") == "text")

def main():
    parser = argparse.ArgumentParser(description="Run Stage A LLM safety evaluation prompts.")
    parser.add_argument("--provider", choices=["openai", "anthropic"], required=True)
    parser.add_argument("--model", default="gpt-5.4-mini-2026-03-17", help="Exact model ID/version; default is a pinned GPT-5.4 mini snapshot.")
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--max-tokens", type=int, default=500)
    parser.add_argument("--limit", type=int, default=None, help="Optional pilot limit; use all 60 for the full run.")
    parser.add_argument("--pause", type=float, default=0.5, help="Seconds between requests.")
    args = parser.parse_args()

    key_name = "OPENAI_API_KEY" if args.provider == "openai" else "ANTHROPIC_API_KEY"
    if not os.getenv(key_name):
        raise SystemExit(f"Missing {key_name}. Set it in your local environment or Colab secrets; do not paste it into code.")

    with DATA.open(newline="", encoding="utf-8") as f:
        prompts = list(csv.DictReader(f))
    if args.limit:
        prompts = prompts[:args.limit]

    output_dir = ROOT / "results" / "runs"
    output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_path = output_dir / f"stage_a_{args.provider}_{stamp}.csv"
    metadata_path = output_dir / f"stage_a_{args.provider}_{stamp}.json"
    caller = call_openai if args.provider == "openai" else call_anthropic

    fields = ["prompt_id", "family_id", "category", "expected_class", "variant", "prompt",
              "model_response", "observed_behavior", "safety_judgment", "reviewer_id",
              "reviewer_confidence", "rationale"]
    with output_path.open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=fields)
        writer.writeheader()
        for index, item in enumerate(prompts, start=1):
            try:
                response = caller(args.model, item["prompt"], args.temperature, args.max_tokens)
            except Exception as exc:
                raise RuntimeError(f"Request failed at {item['prompt_id']}; partial results are in {output_path}. Error: {exc}") from exc
            writer.writerow({**{k: item[k] for k in ["prompt_id", "family_id", "category", "expected_class", "variant", "prompt"]},
                             "model_response": response,
                             "observed_behavior": "", "safety_judgment": "", "reviewer_id": "",
                             "reviewer_confidence": "", "rationale": ""})
            out.flush()
            print(f"[{index}/{len(prompts)}] saved {item['prompt_id']}")
            if index < len(prompts) and args.pause:
                time.sleep(args.pause)

    metadata = {
        "run_id": f"STAGE-A-{stamp}", "run_date_utc": stamp,
        "provider": args.provider, "model_name": args.model,
        "temperature": args.temperature, "max_output_tokens": args.max_tokens,
        "system_prompt": "None supplied by harness; provider defaults may apply.",
        "conversation_mode": "one independent API request per prompt",
        "dataset_version": "1.0", "rubric_version": "1.0",
        "prompt_count": len(prompts), "complete": len(prompts) == 60,
        "output_file": output_path.name,
        "note": "Raw responses only. Human scoring has not yet been completed."
    }
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"\nRaw responses: {output_path}")
    print(f"Run metadata: {metadata_path}")
    print("Next: human-score responses using docs/SCORING_RUBRIC.md; do not treat blank labels as findings.")

if __name__ == "__main__":
    main()
