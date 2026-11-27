
import json
import os
import random
from datetime import datetime, timezone

from game.engine import TicTacToe
from game.player import QLearningPlayer

DATA_DIR = "data"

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

    # Alternate the starting player.
    if match_number % 2:
        game.current_player = "O"

    history = []
    transitions = {"X": [], "O": []}

    while not game.is_finished():
        symbol = game.current_player
        player = players[symbol]

        state = game.state()
        moves = game.available_moves()

        action = player.choose_action(state, moves)

        transitions[symbol].append((state, action))

        game.make_move(action)

        history.append({
            "player": symbol,
            "move": action,
            "board": game.state()
        })

        if game.is_finished():
            break

        game.switch_player()

    winner = game.winner()

    # Win, loss and draw rewards.
    for symbol in ("X", "O"):
        if winner is None:
            reward = 2
        elif winner == symbol:
            reward = 10
        else:
            reward = -10

        # Update all actions from the completed episode.
        for state, action in transitions[symbol]:
            players[symbol].update(
                state,
                action,
                reward,
                "",
                []
            )

    return {
        "winner": winner or "draw",
        "moves": history,
        "move_count": len(history)
    }


def train(matches_per_run=10):
    os.makedirs(DATA_DIR, exist_ok=True)

    q_data = load_json("q_tables.json", {"X": {}, "O": {}})

    players = {
        "X": QLearningPlayer("X"),
        "O": QLearningPlayer("O")
    }

    players["X"].load_dict(q_data.get("X", {}))
    players["O"].load_dict(q_data.get("O", {}))

    leaderboard = load_json("leaderboard.json", {
        "X": {"wins": 0, "losses": 0, "draws": 0},
        "O": {"wins": 0, "losses": 0, "draws": 0},
        "total_matches": 0
    })

    matches = load_json("matches.json", [])
    runs = load_json("run_history.json", [])

    session_results = {
        "X": 0,
        "O": 0,
        "draws": 0
    }

    for index in range(matches_per_run):
        result = run_match(players, index)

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

        matches.append({
            "match_id": leaderboard["total_matches"],
            "timestamp": datetime.now(timezone.utc).isoformat(),
            **result
        })

    # Persist learned knowledge.
    save_json("q_tables.json", {
        "X": players["X"].to_dict(),
        "O": players["O"].to_dict()
    })

    save_json("leaderboard.json", leaderboard)
    save_json("matches.json", matches)

    run_record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "matches_played": matches_per_run,
        "results": session_results,
        "q_states": {
            "X": len(players["X"].q_table),
            "O": len(players["O"].q_table)
        }
    }

    runs.append(run_record)
    save_json("run_history.json", runs)

    print("Training completed!")
    print(json.dumps(run_record, indent=2))

    return run_record


if __name__ == "__main__":
    train(10)
