
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def git(*args, check=True):
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        check=check,
        capture_output=True,
        text=True
    )


def read_json(path):
    full_path = ROOT / path

    if not full_path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    with full_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def append_log(path, message):
    with (ROOT / path).open("a", encoding="utf-8") as file:
        file.write(message)


def main():
    now = datetime.now(timezone.utc)

    print("=" * 45)
    print("GREEN SQUARES BOT - COMMIT SYSTEM")
    print("=" * 45)

    git("rev-parse", "--is-inside-work-tree")

    leaderboard = read_json("data/leaderboard.json")
    runs = read_json("data/run_history.json")

    if not runs:
        raise RuntimeError("No training sessions found.")

    latest = runs[-1]

    if latest.get("matches_played") != 50:
        raise RuntimeError("Latest session must contain 10 matches.")

    timestamp = now.isoformat()

    report = f"""
=============================================
GREEN SQUARES BOT - TRAINING REPORT
=============================================
Date: {now.date().isoformat()}
Timestamp: {timestamp}

OVERALL STATISTICS
Total matches: {leaderboard['total_matches']}
X wins: {leaderboard['X']['wins']}
O wins: {leaderboard['O']['wins']}
X losses: {leaderboard['X']['losses']}
O losses: {leaderboard['O']['losses']}
Draws: {leaderboard['X']['draws']}

LATEST SESSION
Timestamp: {latest['timestamp']}
Matches played: {latest['matches_played']}
Results: {json.dumps(latest['results'])}
Q-table states: {json.dumps(latest['q_states'])}
=============================================

"""

    append_log("daily_log.txt", report)

    commit_message = (
        "bot: training session "
        f"{now.strftime('%Y-%m-%d %H:%M UTC')}"
    )

    append_log(
        "commit_log.txt",
        f"{timestamp} | {commit_message}\n"
    )

    # Stage all intended project data.
    git(
        "add",
        "data/",
        "daily_log.txt",
        "commit_log.txt"
    )

    # Check staged changes without raising on exit code 1.
    changes = git(
        "diff",
        "--cached",
        "--quiet",
        check=False
    )

    if changes.returncode == 0:
        print("No changes to commit.")
        return

    if changes.returncode != 1:
        raise RuntimeError(f"Git diff failed: {changes.stderr}")

    # Configure Git identity.
    git("config", "user.name", "Green-Squares-Bot")
    git(
        "config",
        "user.email",
        "green-squares-bot@users.noreply.github.com"
    )

    # Commit once.
    git("commit", "-m", commit_message)

    # Push to the current branch.
    git("push", "origin", "HEAD")

    print()
    print("Training session committed and pushed.")
    print(f"Matches this session: {latest['matches_played']}")
    print(f"Total matches: {leaderboard['total_matches']}")
    print("Commit:", commit_message)
    print("=" * 45)


if __name__ == "__main__":
    main()
