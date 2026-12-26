# Tic-Tac-Toe AI

A Python-based Tic-Tac-Toe game where you play against an AI opponent powered by the **Minimax Algorithm** and **Alpha-Beta Pruning**.

## Overview

This project implements a Tic-Tac-Toe game with an AI opponent that analyzes possible moves to make intelligent decisions.

It also allows comparing different search strategies to understand how Alpha-Beta Pruning improves the Minimax algorithm.

## Features

- Play Tic-Tac-Toe against an AI opponent.
- AI decision-making using the Minimax algorithm.
- Alpha-Beta Pruning optimization.
- Adjustable search depth.
- Graphical User Interface (GUI) using Tkinter.
- Compare algorithm performance based on visited nodes and execution time.
- Restart the game at any time.

## Technologies Used

- Python
- Tkinter
- Minimax Algorithm
- Alpha-Beta Pruning

## How to Run

1. Make sure Python is installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run the following command:

```bash
python tic_tac_toe_ai.py
```

## Compare Algorithm Performance

To compare the different Minimax implementations, run:

```bash
python tic_tac_toe_ai.py compare
```

The comparison includes:

- Normal Minimax (Depth 9).
- Minimax with Alpha-Beta Pruning (Depth 9).
- Minimax with Alpha-Beta Pruning (Depth 4).

The program displays the number of visited nodes and execution time for each method.

## How to Play

- You play as **X**.
- The AI plays as **O**.
- Select an empty cell to make your move.
- The game announces the winner or a draw.

## Author

**Mohamed Osama**

GitHub: [mohamed-osama77](https://github.com/mohamed-osama77)
