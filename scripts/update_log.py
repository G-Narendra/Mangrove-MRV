from datetime import datetime
import random
import json
import os

STATE_FILE = "logs/activity-state.json"
LOG_FILE = "logs/daily-log.md"

ideas = [
    "Refined project documentation",
    "Improved algorithm understanding",
    "Reviewed system architecture notes",
    "Studied optimization techniques",
    "Reviewed ML evaluation metrics",
    "Read research papers",
    "Improved code structure",
    "Explored new tooling",
    "Updated learning notes",
    "Reviewed open-source implementations",
    "Tested data preprocessing pipeline",
    "Improved feature engineering approach",
    "Analyzed model performance",
    "Updated project architecture",
    "Reviewed API integration flow",
    "Optimized workflow execution",
    "Worked on deployment planning",
    "Explored cloud deployment options",
    "Improved logging system",
    "Studied satellite data processing"
]

# -------------------------
# CURRENT DATE/TIME (UTC)
# -------------------------
now = datetime.now()
today = now.strftime("%Y-%m-%d")
current_hour = now.hour
weekday = now.weekday()  # 0 = Monday

# -------------------------
# LOAD STATE
# -------------------------
if os.path.exists(STATE_FILE):
    with open(STATE_FILE, "r") as f:
        state = json.load(f)
else:
    state = {}

# -------------------------
# RESET DAILY COUNTER
# -------------------------
if state.get("date") != today:
    # Weekday: wide random spread (1 to 16 commits)
    if weekday < 5:
        daily_target = random.choices(
            [1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16],
            weights=[10, 12, 10, 10, 10, 10, 10, 10, 8, 6, 4]
        )[0]
    # Weekend: lighter but still varied (1 to 10 commits)
    else:
        daily_target = random.choices(
            [1, 2, 3, 4, 6, 8, 10],
            weights=[20, 20, 15, 15, 12, 10, 8]
        )[0]

    state = {
        "date": today,
        "commits_today": 0,
        "daily_target": daily_target
    }

# -------------------------
# STOP IF TARGET REACHED
# -------------------------
if state["commits_today"] >= state["daily_target"]:
    print("Daily target already reached")
    exit()

# -------------------------
# ACTIVE HOURS & STREAK SAFETY NET
# -------------------------
remaining_commits = state["daily_target"] - state["commits_today"]
remaining_hours = 24 - current_hour

must_commit_now = (
    # Guarantee at least 1 commit for the day once it's 19:00 UTC or later
    (state["commits_today"] == 0 and current_hour >= 19)
    # Catch up if running out of hours to hit today's random target
    or (remaining_commits >= remaining_hours)
)

if not must_commit_now:
    active_probability = {
        6: 40,
        7: 55,
        8: 75,
        9: 85,
        10: 90,
        11: 95,
        12: 90,
        13: 85,
        14: 90,
        15: 95,
        16: 95,
        17: 95,
        18: 90,
        19: 85,
        20: 80,
        21: 70,
        22: 55,
        23: 40
    }

    chance = active_probability.get(current_hour, 25)
    roll = random.randint(1, 100)

    if roll > chance:
        print("Skipping this hour naturally")
        exit()

# -------------------------
# RANDOM HUMAN DELAY
# -------------------------
delay_seconds = random.randint(10, 180)
print(f"Human-like delay: {delay_seconds} seconds")

# -------------------------
# GENERATE LOG ENTRY
# -------------------------
timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

entry = f"""## {timestamp}
- {random.choice(ideas)}

"""

with open(LOG_FILE, "a", encoding="utf-8") as f:
    f.write(entry)

# -------------------------
# UPDATE STATE
# -------------------------
state["commits_today"] += 1

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

print(f"Activity generated ({state['commits_today']}/{state['daily_target']})")
