
import json
import os
from datetime import datetime, timezone

from game.engine import TicTacToe
from game.player import QLearningPlayer

DATA_DIR = "data"
MATCHES_PER_RUN = 10


def load_json(filename, default):
    path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(path):
        return default

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(filename, data):
    os.makedirs(DATA_DIR, exist_ok=True)

    path = os.path.join(DATA_DIR, filename)
    temp = path + ".tmp"

    with open(temp, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

    os.replace(temp, path)


def run_match(players, match_number):
    game = TicTacToe()

    # Alternate the starting player globally.
    if match_number % 2 == 1:
        game.current_player = "O"

    history = []

    transitions = {
        "X": [],
        "O": []
    }

    while not game.is_finished():

        symbol = game.current_player
        player = players[symbol]

        state = game.state()
        available_moves = game.available_moves()

        if not available_moves:
            break

        action = player.choose_action(
            state,
            available_moves
        )

        transitions[symbol].append((state, action))

        if not game.make_move(action):
            raise RuntimeError("Agent attempted an invalid move.")

        history.append({
            "player": symbol,
            "move": action,
            "board": game.state()
        })

        if not game.is_finished():
            game.switch_player()

    winner = game.winner()

    # Propagate terminal rewards backwards through each
    # player's own decisions.
    for symbol in ("X", "O"):

        if winner is None:
            terminal_reward = 2
        elif winner == symbol:
            terminal_reward = 10
        else:
            terminal_reward = -10

        future_return = 0.0

        for state, action in reversed(transitions[symbol]):

            future_return = (
                terminal_reward
                + players[symbol].discount * future_return
            )

            players[symbol].update(
                state,
                action,
                future_return,
                "",
                []
            )

    return {
        "winner": winner or "draw",
        "moves": history,
        "move_count": len(history),
        "starting_player": (
            "O" if match_number % 2 == 1 else "X"
        )
    }


def train(matches_per_run=MATCHES_PER_RUN):

    if matches_per_run != 10:
        raise ValueError("This project is configured for 10 matches per run.")

    os.makedirs(DATA_DIR, exist_ok=True)

    # Load previous learning.
    q_data = load_json(
        "q_tables.json",
        {"X": {}, "O": {}}
    )

    players = {
        "X": QLearningPlayer("X"),
        "O": QLearningPlayer("O")
    }

    players["X"].load_dict(q_data.get("X", {}))
    players["O"].load_dict(q_data.get("O", {}))

    # Load persistent statistics.
    leaderboard = load_json(
        "leaderboard.json",
        {
            "X": {"wins": 0, "losses": 0, "draws": 0},
            "O": {"wins": 0, "losses": 0, "draws": 0},
            "total_matches": 0
        }
    )

    matches = load_json("matches.json", [])
    runs = load_json("run_history.json", [])

    starting_total = leaderboard["total_matches"]

    session_results = {
        "X": 0,
        "O": 0,
        "draws": 0
    }

    session_timestamp = datetime.now(timezone.utc).isoformat()

    print("=" * 45)
    print("GREEN SQUARES BOT - TRAINING SESSION")
    print("=" * 45)

    # Run exactly 10 matches.
    for index in range(matches_per_run):

        match_number = starting_total + index

        result = run_match(
            players,
            match_number
        )

        winner = result["winner"]

        if winner == "draw":

            session_results["draws"] += 1

            leaderboard["X"]["draws"] += 1
            leaderboard["O"]["draws"] += 1

        else:

            loser = "O" if winner == "X" else "X"

            session_results[winner] += 1

            leaderboard[winner]["wins"] += 1
            leaderboard[loser]["losses"] += 1

        leaderboard["total_matches"] += 1

        match_record = {
            "match_id": leaderboard["total_matches"],
            "timestamp": datetime.now(timezone.utc).isoformat(),
            **result
        }

        matches.append(match_record)

        print(
            f"Match {index + 1}/{matches_per_run}: "
            f"{winner.upper()} | "
            f"{result['move_count']} moves"
        )

    # Save persistent learning.
    save_json(
        "q_tables.json",
        {
            "X": players["X"].to_dict(),
            "O": players["O"].to_dict()
        }
    )

    # Save overall statistics.
    save_json("leaderboard.json", leaderboard)

    # Save match records.
    save_json("matches.json", matches)

    # Build session history.
    run_record = {
        "timestamp": session_timestamp,
        "matches_played": matches_per_run,
        "starting_match_id": starting_total + 1,
        "ending_match_id": leaderboard["total_matches"],
        "results": session_results,
        "q_states": {
            "X": len(players["X"].q_table),
            "O": len(players["O"].q_table)
        },
        "epsilon": {
            "X": players["X"].epsilon,
            "O": players["O"].epsilon
        }
    }

    runs.append(run_record)

    save_json("run_history.json", runs)

    print()
    print("TRAINING SESSION COMPLETED")
    print("-" * 45)
    print(f"Matches played: {matches_per_run}")
    print(f"X wins: {session_results['X']}")
    print(f"O wins: {session_results['O']}")
    print(f"Draws: {session_results['draws']}")
    print(f"Total matches: {leaderboard['total_matches']}")
    print(f"X Q-states: {len(players['X'].q_table)}")
    print(f"O Q-states: {len(players['O'].q_table)}")
    print("=" * 45)

    return run_record


if __name__ == "__main__":
    train()
