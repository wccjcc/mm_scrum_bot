import sys
from bot.calendar import is_working_day
from bot.mattermost import MattermostBot
from bot.messages import scrum_morning, scrum_night

ALLOWED_JOBS = {"scrum_am", "scrum_pm", "all"}

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: uv run python main.py [scrum_am|scrum_pm|all]")
        raise SystemExit(1)

    job = sys.argv[1].strip()
    if job not in ALLOWED_JOBS:
        print(f"Invalid job: {job} (allowed: {sorted(ALLOWED_JOBS)})")
        raise SystemExit(1)

    # 평일/공휴일만 동작
    if not is_working_day():
        print("Not a working day. Skip.")
        return

    bot = MattermostBot()

    if job in ("all", "scrum_am"):
        bot.send(scrum_morning())

    if job in ("all", "scrum_pm"):
        bot.send(scrum_night())

if __name__ == "__main__":
    main()