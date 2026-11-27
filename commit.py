
import subprocess
import json
import os
from datetime import datetime, timezone, date

def git(*args):
    return subprocess.run(
        ["git", *args],
        check=True,
        capture_output=True,
        text=True
    )

def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def main():
    now = datetime.now(timezone.utc)

    leaderboard = read_json("data/leaderboard.json")
    runs = read_json("data/run_history.json")

    latest = runs[-1]
    today = now.date().isoformat()

    daily_report = [
        "GREEN SQUARES BOT - DAILY REPORT",
        f"Date: {today}",
        "",
        f"Total matches: {leaderboard['total_matches']}",
        f"X wins: {leaderboard['X']['wins']}",
        f"O wins: {leaderboard['O']['wins']}",
        f"Draws: {leaderboard['X']['draws']}",
        "",
        f"Latest session: {latest['timestamp']}",
        f"Matches this session: {latest['matches_played']}",
        f"Session results: {json.dumps(latest['results'])}",
        "",
    ]

    with open("daily_log.txt", "a", encoding="utf-8") as f:
        f.write("\n".join(daily_report))

    with open("commit_log.txt", "a", encoding="utf-8") as f:
        f.write(
            f"{now.isoformat()} - "
            f"Completed {latest['matches_played']} matches\n"
        )

    git("add", "data/", "daily_log.txt", "commit_log.txt")

    changes = git("diff", "--cached", "--quiet")

    # git diff --quiet returns 1 when changes exist.
    # Use returncode instead of check=True for this check.
    if changes.returncode == 0:
        print("No changes to commit.")
        return


        

    git(
        "commit",
        "-m",
        f"bot: complete training session {now.strftime('%Y-%m-%d %H:%M UTC')}"
    )

    git("push", "origin", "HEAD")

    print("Training data committed and pushed.")

if __name__ == "__main__":
    main()
