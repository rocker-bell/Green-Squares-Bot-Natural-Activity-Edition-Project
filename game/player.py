
import random

class QLearningPlayer:
    def __init__(
        self,
        symbol,
        learning_rate=0.1,
        discount=0.9,
        epsilon=0.15
    ):
        self.symbol = symbol
        self.learning_rate = learning_rate
        self.discount = discount
        self.epsilon = epsilon
        self.q_table = {}

    def get_q(self, state, action):
        return self.q_table.get(state, {}).get(str(action), 0.0)

    def choose_action(self, state, available_moves):
        if random.random() < self.epsilon:
            return random.choice(available_moves)

        values = [
            self.get_q(state, move)
            for move in available_moves
        ]

        best_value = max(values)
        best_moves = [
            move for move, value in zip(available_moves, values)
            if value == best_value
        ]

        return random.choice(best_moves)

    def update(self, state, action, reward, next_state, next_moves):
        old_value = self.get_q(state, action)

        future_value = (
            max(self.get_q(next_state, move) for move in next_moves)
            if next_moves else 0.0
        )

        new_value = old_value + self.learning_rate * (
            reward + self.discount * future_value - old_value
        )

        self.q_table.setdefault(state, {})[str(action)] = round(
            new_value, 6
        )

    def to_dict(self):
        return self.q_table

    def load_dict(self, data):
        self.q_table = data or {}
