#!/usr/bin/env python3
"""Pick one new story that does not repeat the last 5 stories.

Usage:
    python3 engine/pick_story.py
    python3 engine/pick_story.py --seed 7
    python3 engine/pick_story.py --commit
"""
import argparse, csv, json, os, random, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BANK = os.path.join(HERE, "story_bank.json")
LOG = os.path.join(ROOT, "templates", "rotation_log.csv")

def read_log():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline="") as f:
        return list(csv.DictReader(f))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--commit", action="store_true",
                    help="record the pick in rotation_log.csv")
    args = ap.parse_args()

    bank = json.load(open(BANK))
    log = read_log()
    recent = log[-5:]
    used_food = {r["main_food"].strip().lower() for r in recent}
    used_setting = {r["setting"].strip().lower() for r in recent}
    used_title = {r["title"].strip().lower() for r in log}

    candidates = [s for s in bank
                  if s["main_food"].lower() not in used_food
                  and s["setting"].lower() not in used_setting
                  and s["title"].lower() not in used_title]
    if not candidates:
        candidates = [s for s in bank if s["title"].lower() not in used_title]
    if not candidates:
        print("All seeds are used. Add new seeds to story_bank.json.")
        sys.exit(1)

    rng = random.Random(args.seed)
    pick = rng.choice(candidates)

    print("# Story Brief")
    print()
    print(f"- Title: {pick['title']}")
    print(f"- Setting: {pick['setting']}")
    print(f"- Main ingredient: {pick['main_ingredient']}")
    print(f"- Final food: {pick['main_food']}")
    print(f"- Companion drink: {pick['drink']}")
    print(f"- Red accent: {pick['accent']}")
    print(f"- Companion animal: {pick['companion']}")
    print(f"- Sweater sleeve color: {pick['sleeve']}")
    print(f"- Activity chain: {pick.get('activity_chain','')}")
    print(f"- Payoff: {pick.get('payoff','')}")
    print()
    print("Next step: build a causal shot manifest using 02_STORY_ENGINE.md.")
    print("Plan adaptive START/ACTION/RESULT anchors and approve individual frames.")
    print("Follow 03_SHEET_16.md and 04_VIDEO_GENERATE.md for storyboard and animation.")

    if args.commit:
        new = not os.path.exists(LOG)
        with open(LOG, "a", newline="") as f:
            writer = csv.writer(f)
            if new:
                writer.writerow(["date","title","setting","main_food",
                                 "drink","accent","companion","sleeve"])
            writer.writerow([date.today().isoformat(), pick["title"],
                             pick["setting"], pick["main_food"], pick["drink"],
                             pick["accent"], pick["companion"], pick["sleeve"]])
        print()
        print(f"Recorded in {LOG}")

if __name__ == "__main__":
    main()

