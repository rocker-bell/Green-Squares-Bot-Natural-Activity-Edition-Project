🟩 Green Squares Bot — Natural Activity Edition

An autonomous Tic-Tac-Toe self-play experiment powered by Python, Q-learning and GitHub Actions.

Overview

Green Squares Bot is an experimental autonomous agent that continuously plays Tic-Tac-Toe against itself, learns from its matches, records its experiences and maintains persistent training data.

The project also demonstrates how GitHub Actions can automate Python applications, maintain datasets and document activity through version control.

Daily Activity

The bot runs three times per day.

Session	UTC	Matches
Morning	08:00	10
Afternoon	14:00	10
Evening	20:00	10
Daily total		30
Features
Autonomous self-play.
Independent X and O learning agents.
Persistent Q-learning tables.
Match history collection.
Win/loss/draw statistics.
Automated GitHub Actions.
Training history and daily reports.
Automated data commits.
Technology
Python 3
Q-learning
JSON data storage
Git and GitHub
GitHub Actions
Repository Data
File	Purpose
matches.json	Individual match records
q_tables.json	Learned agent knowledge
leaderboard.json	Overall player statistics
run_history.json	Training session records
daily_log.txt	Human-readable reports
commit_log.txt	Automated commit history
Running Locally

Clone the repository:

bash
git clone YOUR_REPOSITORY_URL
cd Green-Squares-Bot-Natural-Activity-Edition-Project


Run a training session:

bash
python -m game.trainer


Run the commit script:

bash
python commit.py

Long-Term Goals
Visualize learning progress.
Compare different AI strategies.
Export match datasets for analysis.
Develop a public training dashboard.
Experiment with alternative reinforcement-learning algorithms.
Philosophy

Every match produces data. Every training session contributes to the experiment. Every saved dataset preserves an opportunity for future analysis.

30 matches per day. Continuous experimentation. Persistent knowledge.