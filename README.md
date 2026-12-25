# Rock-Paper-Scissors-Ai

Rock, paper, scissors in Python, where the computer learns your patterns.

## Run it

Needs Python 3.6 or newer. No extra libraries.

```bash
python rps.py
```

Type `r`, `p` or `s` to play, `stats` to see your record, or `q` to quit.

## Features

- First to 5 wins a match
- Text pictures of each move
- Coloured results and score bars
- Winning streaks and match statistics
- The computer keeps learning across matches

## How the AI works

The computer records your moves. It looks at what you usually played after your last two moves (or last one), predicts your next move and plays the move that beats it. This is a simple frequency-based prediction, similar to a Markov chain.

It does well against repeated patterns. Against truly random moves it has no advantage.
