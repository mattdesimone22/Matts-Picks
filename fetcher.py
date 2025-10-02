# fetcher.py
# This script should fetch MLB schedule & stats and write them into picks_today.json
import json, datetime

today = datetime.date.today().isoformat()
sample_picks = {
    "date": today,
    "games": [
        {"matchup": "Yankees vs Red Sox", "pick": "Yankees ML", "edge": 0.12, "reason": "Better bullpen xFIP and wRC+ vs RHP"}
    ]
}
with open("picks_today.json", "w") as f:
    json.dump(sample_picks, f, indent=2)

print("Picks updated for", today)
