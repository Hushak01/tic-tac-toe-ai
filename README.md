# Tic-Tac-Toe AI Game (Python)

![Python](https://img.shields.io/badge/Python-3.x-blue)
![AI](https://img.shields.io/badge/AI-Minimax-green)
![Algorithm](https://img.shields.io/badge/Algorithm-Alpha--Beta%20Pruning-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

A terminal-based Tic-Tac-Toe game implemented in Python, featuring multiple AI difficulty levels – including an optimal AI powered by Minimax with Alpha-Beta pruning.

The project demonstrates game state modeling, algorithm design, and AI decision-making, with a clean separation between game logic, AI engine, and user interface.

## Features

*   Play Tic-Tac-Toe in the terminal
*   Three AI difficulty levels:
    *   Easy – random moves
    *   Medium – rule-based strategy (win/block/center/corners)
    *   Hard – optimal AI using Minimax + Alpha-Beta pruning
*   Clean and readable board display
*   Input validation for user moves
*   Game state tracking (win, loss, draw)
*   Session statistics across multiple games
*   Alternating starting player between rounds

## Project Purpose

This project was built to explore:

*   Game AI development
*   Recursive search algorithms (Minimax)
*   Alpha-Beta pruning optimization
*   Object-oriented design in Python
*   Separation of concerns (logic vs UI)

It demonstrates how classical AI techniques can be applied to simple games.

## AI Strategy Overview

### Easy Mode

*   Selects a random valid move.

### Medium Mode

Applies simple heuristics:

1.  Play winning move if available
2.  Block opponent's winning move
3.  Take center if free
4.  Prefer corners
5.  Otherwise choose any valid move

### Hard Mode (Optimal AI)

Uses Minimax with Alpha-Beta pruning

*   Explores all possible game states recursively
*   Maximizes AI score while minimizing opponent score
*   Uses pruning to reduce unnecessary computations

#### Scoring System

*   Win → +10 - depth
*   Loss → depth - 10
*   Draw → 0

This ensures:

*   Faster wins are preferred
*   Losses are delayed as much as possible

## Example Gameplay

```
   0   1   2
0  X | O | X
  ---+---+---
1  O | X | O 
  ---+---+---
2  O |   | O
```

## Project Structure

```
TicTacToeGame.py    # Complete implementation (game logic + AI + CLI)
README.md           # Project documentation
```

## How to Run

### Requirements

```
Python 3.x
```

### Run the game

```bash
python TicTacToeGame.py
```

## Game Flow

1.  Choose difficulty level
2.  Play against the AI
3.  Enter moves using row and column indices
4.  Game ends when:
    *   A player wins
    *   The board is full (draw)
5.  Option to replay with alternating starting player

## Concepts Demonstrated

This project demonstrates key computer science concepts:

*   Minimax algorithm
*   Alpha-Beta pruning
*   Recursive game tree search
*   State space exploration
*   Heuristic decision-making
*   Object-oriented programming (OOP)
*   Separation of concerns (engine vs interface)

## Possible Improvements

Future enhancements could include:

*   Graphical user interface (GUI)
*   Refactoring into multiple modules (engine, board, CLI)
*   Unit testing for game logic and AI
*   Support for human vs human mode
*   Adjustable board size (NxN)
*   AI vs AI simulation mode

## Author

Hussein Abdul-Moeen Ahmed Abdul-Rahman
Computer and Control Systems Engineering Graduate
Interested in AI systems, algorithms, and software engineering

## License

This project is licensed under the MIT License.
