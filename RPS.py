"""Rock, paper, scissors against a computer that learns your patterns."""

import os
import random
from collections import Counter

MOVES = ["rock", "paper", "scissors"]
SHORTCUTS = {"r": "rock", "p": "paper", "s": "scissors"}
# The key is beaten by the value.
BEATEN_BY = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
TARGET = 5  # The first to win this many rounds takes the match.

ART = {
    "rock": r"""
     _____
    /     \
   |       |
    \_____/
""",
    "paper": r"""
    _______
   |  ---  |
   |  ---  |
   |_______|
""",
    "scissors": r"""
   __    __
   \ \  / /
    \ \/ /
    ()  ()
""",
}

COLOURS = {"win": "\033[92m", "lose": "\033[91m", "draw": "\033[93m"}
RESET = "\033[0m"


def predict(history):
    """Guess the player's next move, or return None if there is not enough data.

    It first looks at what the player usually did after their last two moves,
    then after their last one move, then at their favourite move overall.
    """
    for length in (2, 1, 0):
        if len(history) <= length:
            continue
        recent = history[len(history) - length:]
        followers = Counter(
            history[i + length]
            for i in range(len(history) - length)
            if history[i:i + length] == recent
        )
        if followers:
            best = max(followers.values())
            return random.choice([m for m, n in followers.items() if n == best])
    return None


def computer_move(history):
    """Play the move that beats the prediction. Without data, pick at random."""
    guess = predict(history)
    if guess is None:
        return random.choice(MOVES)
    return BEATEN_BY[guess]


def winner(player, computer):
    """Return 'win', 'lose' or 'draw' from the player's point of view."""
    if player == computer:
        return "draw"
    return "lose" if BEATEN_BY[player] == computer else "win"


def show_stats(history, score):
    rounds = len(history)
    if rounds == 0:
        print("No rounds played yet.")
        return
    print(f"Rounds: {rounds} | Wins: {score['win']} | "
          f"Losses: {score['lose']} | Draws: {score['draw']}")
    print(f"Your win rate: {score['win'] / rounds:.0%}")
    move, count = Counter(history).most_common(1)[0]
    print(f"Your most used move: {move} ({count} times)")


def play_match(history):
    """Play until someone reaches TARGET wins. Return False if the player quits."""
    score = Counter()
    rounds_before = len(history)
    streak = best_streak = 0

    while score["win"] < TARGET and score["lose"] < TARGET:
        answer = input("\nYour move: ").strip().lower()
        if answer == "q":
            return False
        if answer == "stats":
            show_stats(history[rounds_before:], score)
            continue

        move = SHORTCUTS.get(answer, answer)
        if move not in MOVES:
            print("Please type r, p, s, stats or q.")
            continue

        # The computer chooses before it records your current move, so it can't cheat.
        reply = computer_move(history)
        result = winner(move, reply)
        history.append(move)
        score[result] += 1
        streak = streak + 1 if result == "win" else 0
        best_streak = max(best_streak, streak)

        print(f"\nYOU: {move.upper()}{ART[move]}")
        print(f"COMPUTER: {reply.upper()}{ART[reply]}")
        messages = {"win": "You win!", "lose": "Computer wins.", "draw": "Draw."}
        print(COLOURS[result] + messages[result] + RESET)
        if streak >= 3:
            print(f"You are on a {streak}-win streak!")
        print(f"You      [{'#' * score['win']:<{TARGET}}] {score['win']}")
        print(f"Computer [{'#' * score['lose']:<{TARGET}}] {score['lose']}")

    if score["win"] == TARGET:
        print("\n*** YOU WON THE MATCH! ***")
    else:
        print("\n*** THE COMPUTER WON THE MATCH ***")
    show_stats(history[rounds_before:], score)
    print(f"Best winning streak: {best_streak}")
    return True


def main():
    os.system("")  # Turns on colours in the Windows terminal.
    history = []  # Kept between matches, so the computer keeps learning.
    print("=== ROCK, PAPER, SCISSORS AI ===")
    print(f"First to {TARGET} wins. The computer learns as you play.")
    print("Type r, p or s. Type stats to see your record, or q to quit.")

    try:
        while play_match(history):
            if input("\nPlay again? (y/n) ").strip().lower() != "y":
                break
    except (KeyboardInterrupt, EOFError):
        print()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
