# 🟩 Green Squares Bot — Natural Activity Edition

A playful experiment combining machine learning, self-play, data collection and GitHub automation.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Q--Learning-brightgreen)
![Automation](https://img.shields.io/badge/Automation-GitHub%20Actions-2088FF?logo=github-actions&logoColor=white)
![Project](https://img.shields.io/badge/Project-Educational-orange)
![Status](https://img.shields.io/badge/Status-Active-success)

---

## 🌱 What is this project?

Green Squares Bot is a fun educational experiment built around a simple idea:

> What happens when we combine a small machine-learning experiment with GitHub's automation tools and contribution-square system?

The project features two autonomous Tic-Tac-Toe agents that play against each other, learn from their experiences, record their matches and preserve their training data.

GitHub Actions periodically runs the experiment, while Git commits preserve the generated datasets and document its progress.

The result is a small autonomous learning laboratory that also demonstrates how GitHub repositories can be used to host, automate and document ongoing technical experiments.

---

## 🎯 Project philosophy

This project combines three interesting concepts:

- **Machine learning:** Agents learn through self-play and reinforcement learning.
- **Data collection:** Every match contributes to a persistent dataset that can be explored, analyzed and reused in future machine-learning experiments.
- **GitHub technologies:** GitHub Actions, Git commits, repository history and the contribution-square system provide an interesting environment for demonstrating automation.

The green contribution squares are part of the fun visual inspiration behind the project, while the actual purpose is to explore learning, data and automation.

---

## 📚 Educational purpose and responsible use

Green Squares Bot is strictly an educational and experimental project.

It is intended to demonstrate and explore:

- Basic reinforcement learning.
- Self-play between autonomous agents.
- Persistent machine-learning data.
- JSON-based dataset management.
- Python automation.
- Git and version-control workflows.
- GitHub Actions and scheduled tasks.
- Repository activity and the contribution-square visualization system.

This project is not intended for commercial use, deceptive activity, manipulation of GitHub's contribution system, or circumvention of GitHub platform rules.

It does not attempt to exploit GitHub, artificially inflate activity through unrelated or meaningless changes, or misrepresent its results.

Its commits are associated with actual training sessions, generated reports and meaningful changes to experimental data.

The contribution-square system is simply an interesting part of the educational experiment: a way to observe how automated, legitimate repository work appears over time.

---

## 🤖 How does it work?

Two independent Q-learning agents play Tic-Tac-Toe against each other.

After every match:

- The winner and match history are recorded.
- The agents update their Q-tables.
- The leaderboard is updated.
- Training statistics are preserved.
- The next session can continue from previously saved knowledge.

GitHub Actions automates the process.

---

## ⏱️ Daily training schedule

The bot is configured for five scheduled sessions per day.

| Session | UTC | Matches |
| :--- | :---: | :---: |
| Morning | `08:00` | 10 |
| Afternoon | `14:00` | 10 |
| Early evening | `18:00` | 10 |
| Evening | `20:00` | 10 |
| Late night | `23:30` | 10 |
| **Daily total** | | **50** |

> These are scheduled execution times, not guaranteed exact start times.

---

## 📊 Long-term experiment targets

| Period | Target matches |
| :--- | :---: |
| Daily | 50 |
| Weekly | 350 |
| Monthly (30 days) | 1,500 |
| Yearly | 18,250 |

> These are theoretical targets assuming all scheduled sessions complete successfully.

---

## 🧠 Machine-learning component

The project uses Q-learning, a reinforcement-learning technique.

Each agent maintains its own Q-table, recording the estimated value of actions in different board states.

The learning data is persistent, meaning agents can continue learning across multiple executions.

The generated data can later be used for:

- Learning-curve visualization.
- Strategy comparison.
- Historical performance analysis.
- Machine-learning experiments.
- Dataset exports.
- Training and evaluating alternative agents.

---

## 🗂️ Repository structure

```text
Green-Squares-Bot-Natural-Activity-Edition/
│
├── .github/
│   └── workflows/
│       └── daily-play.yml
│
├── data/
│   ├── leaderboard.json
│   ├── matches.json
│   ├── q_tables.json
│   └── run_history.json
│
├── game/
│   ├── engine.py
│   ├── player.py
│   ├── trainer.py
│   └── __init__.py
│
├── commit.py
├── commit_log.txt
├── daily_log.txt
├── LICENSE
├── progress.md
└── README.md
```

---

## 📁 Data documentation

| File | Purpose |
| :--- | :--- |
| `leaderboard.json` | Overall wins, losses and draws |
| `matches.json` | Individual match records |
| `q_tables.json` | Persistent machine-learning knowledge |
| `run_history.json` | Training session statistics |
| `daily_log.txt` | Human-readable daily reports |
| `commit_log.txt` | Automated commit records |

The generated datasets are an important part of the project, not just temporary game output. They can be reused for future experiments and analytical projects.

---

## ⚙️ Technologies

- Python 3.12
- Q-learning
- Reinforcement learning
- JSON
- Git
- GitHub
- GitHub Actions
- GitHub contribution graph

---

## 🚀 Running locally

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Green-Squares-Bot-Natural-Activity-Edition
```

Run a training session:

```bash
python -m game.trainer
```

Commit the generated data:

```bash
python commit.py
```

Each training session runs 10 matches.

---

## 🔮 Future ideas

- Visualize agent learning curves.
- Compare Q-learning with random and minimax opponents.
- Export match data to CSV.
- Create a GitHub Pages dashboard.
- Analyze the evolution of agent strategies.
- Experiment with alternative reinforcement-learning algorithms.
- Build a public dataset from the accumulated match records.

---

## 🟩 Why Green Squares?

The project takes inspiration from GitHub's green contribution squares.

Instead of treating those squares as the objective, we use them as a visual representation of a fun ongoing technical experiment.

Behind every meaningful update is a training session, a dataset modification or a documented improvement.

**50 matches a day. Persistent learning. Real data. Automated experimentation.**

---

*Green Squares Bot is an independent educational project. It is not affiliated with, endorsed by, or sponsored by GitHub.*
