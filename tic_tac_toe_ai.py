
import sys

human = "X"
ai = "O"
empty = " "

win_lines = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def new_board():
    return [empty] * 9


def available_moves(board):
    return [i for i in range(9) if board[i] == empty]


def make_move(board, move, player):
    new = board[:]
    new[move] = player
    return new


def is_valid_move(board, move):
    return isinstance(move, int) and 0 <= move <= 8 and board[move] == empty


def get_winner(board):
    for a, b, c in win_lines:
        if board[a] != empty and board[a] == board[b] == board[c]:
            return board[a]
    if empty not in board:
        return "Draw"
    return None


def evaluate(board):
    score = 0
    for line in win_lines:
        marks = [board[i] for i in line]
        ai_count = marks.count(ai)
        human_count = marks.count(human)

        if human_count == 0:
            score += {0: 0, 1: 1, 2: 10, 3: 100}[ai_count]

        if ai_count == 0:
            score -= {0: 0, 1: 1, 2: 10, 3: 100}[human_count]

    return score


def minimax(board, depth, is_maximizing, alpha, beta, use_pruning, counter):
    counter[0] += 1

    winner = get_winner(board)

    if winner == ai:
        return 1000 + depth

    if winner == human:
        return -1000 - depth

    if winner == "Draw":
        return 0

    if depth == 0:
        return evaluate(board)

    if is_maximizing:
        best = float("-inf")

        for move in available_moves(board):
            score = minimax(
                make_move(board, move, ai),
                depth - 1,
                False,
                alpha,
                beta,
                use_pruning,
                counter
            )

            best = max(best, score)

            if use_pruning:
                alpha = max(alpha, best)
                if beta <= alpha:
                    break

        return best

    else:
        best = float("inf")

        for move in available_moves(board):
            score = minimax(
                make_move(board, move, human),
                depth - 1,
                True,
                alpha,
                beta,
                use_pruning,
                counter
            )

            best = min(best, score)

            if use_pruning:
                beta = min(beta, best)
                if beta <= alpha:
                    break

        return best


def best_move(board, depth_limit=9, use_pruning=True):
    counter = [0]
    best_score = float("-inf")
    move_choice = None
    alpha = float("-inf")
    beta = float("inf")

    for move in available_moves(board):
        score = minimax(
            make_move(board, move, ai),
            depth_limit - 1,
            False,
            alpha,
            beta,
            use_pruning,
            counter
        )

        if score > best_score:
            best_score = score
            move_choice = move

        if use_pruning:
            alpha = max(alpha, best_score)

    return move_choice, counter[0]


def compare_improvements():
    import time

    board = new_board()
    board = make_move(board, 0, human)

    print("Board: Human played at position 0, AI's turn\n")
    print(f"{'Method':<32}{'Nodes':>10}{'Time (seconds)':>16}")
    print("-" * 58)

    for name, depth, pruning in [
        ("Normal Minimax (Depth 9)", 9, False),
        ("Minimax + Alpha-Beta (Depth 9)", 9, True),
        ("Minimax + Alpha-Beta (Depth 4)", 4, True),
    ]:
        start_time = time.time()
        move, nodes = best_move(board, depth, pruning)

        print(f"{name:<32}{nodes:>10}{time.time() - start_time:>16.4f}")


def run_gui():
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.title("Tic-Tac-Toe vs AI")
    root.resizable(False, False)

    state = {"board": new_board(), "over": False}

    use_pruning = tk.BooleanVar(value=True)
    depth_var = tk.IntVar(value=9)

    status = tk.Label(root, text="Your turn! (You are X)", font=("Arial", 14))
    status.grid(row=0, column=0, columnspan=3, pady=8)

    buttons = []

    def refresh():
        for i, b in enumerate(buttons):
            b.config(text=state["board"][i])

    def end_check():
        result = get_winner(state["board"])

        if result is None:
            return False

        state["over"] = True

        if result == "Draw":
            status.config(text="Draw!")

        elif result == human:
            status.config(text="You Win!")

        else:
            status.config(text="AI Wins!")

        return True

    def ai_turn():
        move, nodes = best_move(
            state["board"],
            depth_var.get(),
            use_pruning.get()
        )

        state["board"] = make_move(state["board"], move, ai)

        refresh()

        if not end_check():
            status.config(text=f"Your turn! (AI visited {nodes} nodes)")
        else:
            status.config(text=status.cget("text") + f" ({nodes} nodes)")

    def on_click(i):
        if state["over"]:
            return

        if not is_valid_move(state["board"], i):
            messagebox.showwarning(
                "Invalid Move",
                "This cell is not empty. Choose another cell."
            )
            return

        state["board"] = make_move(state["board"], i, human)

        refresh()

        if not end_check():
            ai_turn()

    def restart():
        state["board"] = new_board()
        state["over"] = False

        refresh()

        status.config(text="Your turn! (You are X)")

    for i in range(9):
        b = tk.Button(
            root,
            text=" ",
            font=("Arial", 32),
            width=4,
            height=1,
            command=lambda i=i: on_click(i)
        )

        b.grid(
            row=1 + i // 3,
            column=i % 3,
            padx=2,
            pady=2
        )

        buttons.append(b)

    opts = tk.Frame(root)
    opts.grid(row=4, column=0, columnspan=3, pady=6)

    tk.Checkbutton(
        opts,
        text="Alpha-Beta",
        variable=use_pruning
    ).pack(side="left", padx=6)

    tk.Label(opts, text="Depth:").pack(side="left")

    tk.Spinbox(
        opts,
        from_=1,
        to=9,
        width=3,
        textvariable=depth_var
    ).pack(side="left", padx=4)

    tk.Button(
        root,
        text="New Game",
        command=restart
    ).grid(row=5, column=0, columnspan=3, pady=8)

    root.mainloop()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "compare":
        compare_improvements()
    else:
        run_gui()
